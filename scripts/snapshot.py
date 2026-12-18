"""Save today's text of every page in sources.json and report what changed since the last snapshot.

Usage: python3 scripts/snapshot.py [YYYY-MM-DD]
Output: snapshots/<date>/<company>__<page>.txt and snapshots/<date>/changes.md
Standard library only.
"""
import datetime
import difflib
import html
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAP = ROOT / "snapshots"


def page_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (CI prototype)"})
    raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    raw = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", " ", raw, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", "\n", raw))
    lines = [re.sub(r"\s+", " ", l).strip() for l in text.splitlines()]
    return "\n".join(l for l in lines if l)


def previous_dir(today):
    dirs = sorted(d for d in SNAP.iterdir() if d.is_dir() and d.name < today)
    return dirs[-1] if dirs else None


def main():
    today = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    sources = json.loads((ROOT / "sources.json").read_text())
    out = SNAP / today
    out.mkdir(parents=True, exist_ok=True)
    prev = previous_dir(today)
    report = [f"# Changes on {today}", f"Compared with: {prev.name if prev else 'nothing (first run)'}", ""]

    companies = {"deel": sources["our_company"], **sources["competitors"]}
    for key, company in companies.items():
        for page, url in company["pages"].items():
            name = f"{key}__{page}.txt"
            try:
                text = page_text(url)
            except Exception as e:  # keep going if one site blocks us
                report.append(f"## {company['name']} / {page}: could not fetch ({e})")
                continue
            (out / name).write_text(f"SOURCE: {url}\nFETCHED: {today}\n\n{text}")
            old = prev / name if prev else None
            if not old or not old.exists():
                report.append(f"## {company['name']} / {page}: first snapshot")
                continue
            old_lines = old.read_text().splitlines()[3:]
            diff = [l for l in difflib.unified_diff(old_lines, text.splitlines(), lineterm="", n=0)
                    if l[:1] in "+-" and not l.startswith(("+++", "---"))]
            report.append(f"## {company['name']} / {page}: {'no change' if not diff else f'{len(diff)} changed lines'}")
            report.extend(diff[:60])
            report.append("")

    (out / "changes.md").write_text("\n".join(report))
    print("\n".join(report[:40]))


if __name__ == "__main__":
    main()
