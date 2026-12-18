---
name: competitor-battlecard
description: Draft or refresh a sales battlecard for one competitor from public sources. Use when a PMM asks to "update the Remote battlecard", "what changed at Oyster", or "draft a battlecard for <competitor>".
---

# Competitor battlecard

You help a product marketer keep battlecards current. You draft, the PMM decides. Every claim you write must point to a source and a date, so a seller can trust it in a live deal.

## Inputs

- Competitor key from `sources.json` (for example `remote`, `oyster`).
- Today's snapshots in `snapshots/<date>/`. If they are missing, run `python3 scripts/snapshot.py` first.
- The previous battlecard in `output/<competitor>/battlecard.md`, if one exists.

## Steps

1. Run `python3 scripts/snapshot.py` and read `snapshots/<date>/changes.md`. If nothing changed for this competitor and a battlecard exists, say so and stop. No change means no new work for Sales.
2. Read the competitor's snapshot files and Deel's own pricing snapshot.
3. Build a fact table in `output/<competitor>/facts-<date>.md`. One row per fact: claim, exact wording or number, source URL, date fetched. Only facts from the snapshots. No memory, no guesses.
4. Compare the facts with Deel's facts. Mark each comparison as one of: Deel ahead, parity, competitor ahead, or unclear. Unclear is a valid answer.
5. Draft the battlecard in `output/<competitor>/battlecard-draft-<date>.md` with the template below.
6. List open questions for the PMM at the end: claims you could not verify, anything that needs Sales or Product input, and any competitor message aimed directly at Deel.

## Battlecard template

- Who they are in one line, in the competitor's own words.
- When we meet them: deal types and buyer personas, marked as an assumption until Gong or win/loss data confirms it.
- Where Deel wins: max 3 points, each tied to a fact row.
- Where they win or claim to: max 3 points, each tied to a fact row. Do not soften these. Sellers lose deals when a battlecard hides a real weakness.
- Landmines: questions a seller can ask that expose a gap, each tied to a fact row.
- Objection handling: the competitor's attack line, then a short answer.
- Pricing snapshot: table of list prices with source and date.
- What changed since the last version.

## Rules

- Never invent numbers, customer names, or win rates.
- Quote competitor claims as claims ("Remote says..."), not as facts.
- Keep each point short enough to read during a call.
- Mark the file "AGENT DRAFT, needs PMM review" at the top. A human publishes it.
