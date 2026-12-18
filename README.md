# Battlecard agent: Deel vs Remote

I built this to answer two questions a PMM deals with every week. How do you make a battlecard without spending two days on research? And how do you keep it true after competitors change their pricing and messaging?

The answer here is a small agent. It does the research and the first draft. A PMM decides what goes to Sales.

## Start here

- [Battlecard, PMM version](output/remote/battlecard-pmm-2026-12-17.md): the card a seller would use.
- [Agent draft](output/remote/battlecard-draft-2026-12-17.md): what the agent wrote before my review. Compare the two to see what the PMM changed.
- [Fact table](output/remote/facts-2026-12-17.md): 30 facts, each with its source page.

## What the first run found

- Remote has a full "Deel vs Remote" page and offers to cover exit fees for customers who leave Deel.
- One of Remote's attacks is out of date. It says Deel has no recruitment tools, but Deel's pricing page lists an ATS and recruitment plans.
- Two Remote attacks, on entities and on liability, need an answer from Legal before Sales uses one. The card says so instead of guessing.

## How it works

1. `scripts/snapshot.py` saves the text of every page in `sources.json` (Deel, Remote, Oyster) and shows what changed since the last run.
2. The skill in `.claude/skills/competitor-battlecard/SKILL.md` turns the snapshots into a fact table, then drafts a battlecard: where Deel wins, where the competitor wins, landmines, objections, and prices.
3. A PMM reviews the draft, fixes what is wrong, and publishes it. The agent never publishes on its own.

Run it:

```
python3 scripts/snapshot.py
```

Then ask Claude Code: "update the Remote battlecard".

## Rules the agent follows

- Every claim points to a source and a date. Sellers stop trusting a battlecard the first time a claim turns out wrong on a call.
- The draft names the competitor's real strengths. A card that hides them loses deals.
- If nothing changed on the tracked pages, the agent stops. No change means no new work for Sales.
- Anything it cannot verify goes to open questions for the PMM, Legal, or Finance.

## What I would build next

1. The same process for every competitor, run every week.
2. A chatbot for Sales on top of this knowledge base. A seller asks "what do I say when they mention Remote's indemnity?" and gets the current, approved answer with its source. The base updates with every run, so the answers stay current.
3. Gong and win/loss data as sources, so "when we meet them" stops being an assumption.
