# natural-prospects

A small, repeatable model for finding the agent builders Natural (natural.com) can win, built by Siddhant Tiwary as part of an open application. Private.

## The idea
"Agent builder" is too vague. The right prospect is a startup whose **agent does real work for a business and gets stuck at the moment it has to pay a third party that takes cards** (a supplier, carrier, vendor, permit office, booking). That is exactly the moment Natural's card vault, per-purchase approval and limits solve.

## The model (`prospects/model.py`)
Fit score out of 100:

| Factor | Points |
|---|---|
| Agent pays a third party today (live 30, planned 15) | 30 |
| Spending a business's money (consumer 8) | 15 |
| Segment = Natural's design-partner verticals (logistics, procurement, property mgmt, field services, construction, restaurants, healthcare ops, hospitality); travel 8 | 15 |
| Seed to Series A (Series B 8) | 15 |
| No in-house payments team (unknown 5) | 10 |
| Buying signal: hiring for payments 10, public pain 8, recent launch 6, recent YC 5 (max) | 10 |
| Warm path (shared investor etc.) | 5 |

Tier A = 70+, B = 50-69. Hard drops: collects money instead of spending it, never pays a third party, late-stage, Natural's partners/backers/competitors (`data/exclusions.json`), no source.

## The pipeline
1. **Find leads** (cheap, wide): `python3 -m prospects.yc --since 2025 > data/yc_leads.csv` keyword-filters recent YC batches for agents that order/book/pay in Natural's segments.
2. **Check buying signals**: `python3 -m prospects.jobs <ats-slug>` scans Ashby/Greenhouse/Lever postings for payments/checkout hiring.
3. **Verify** (human or agent, see `RESEARCH-BRIEF.md`): confirm the agent actually pays someone, find the decision-maker, cite sources. One JSON line per company in `data/candidates_*.jsonl`.
4. **Score + render**: `python3 -m prospects.build` writes `out/ranked.csv` and the one-page `out/Natural_First30Days.pdf`.

Leads are not prospects until step 3. No emails are guessed and nothing is sent by this code.
