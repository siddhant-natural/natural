# natural-prospects

A small, repeatable model for finding the agent builders Natural (natural.com) can win, built by Siddhant Tiwary as part of an open application. Open for the Natural team to read.

## The thesis
**Natural is the company card for AI employees.** So the test for a customer is: *if a person did this agent's job, would the company hand them a card?*

Why it holds: (1) delegated spending needs controls (principal-agent problem), so business money beats consumer money; (2) a workflow is only as autonomous as its last manual step, so the best buyer has automated everything except paying; (3) cards win on the long tail, since big suppliers sell on net-30 invoices while small scattered sellers take cards; (4) startups buy issuing rather than build it (make vs buy).

## The idea in practice
"Agent builder" is too vague. The right prospect is a startup whose **agent does real work for a business and gets stuck at the moment it has to pay a third party that takes cards** (a supplier, carrier, vendor, permit office, booking). That is exactly the moment Natural's card vault, per-purchase approval and limits solve.

## The model (`prospects/model.py`)
Fit score out of 100:

| Factor | Points |
|---|---|
| Agent pays a third party, by card (live+card 25, live+unknown 18, live+invoice 8; planned less) | 25 |
| Spending a business's money (consumer 8) | 15 |
| Pays many small sellers (long tail 10, mixed 5, few big suppliers 0) | 10 |
| Many small payments (10) vs a few large ones (0) | 10 |
| Natural's design-partner verticals 10, travel 6 | 10 |
| Seed to Series A (Series B 5) | 10 |
| Buying signal: hiring for payments 10, public pain 8, recent launch 6, recent YC 5 (max) | 10 |
| No in-house payments team (unknown 3) | 5 |
| Real warm path (YC alone doesn't count) | 5 |

Tier A = 70+, B = 50-69. Tie-break: paying is the one step still done by a human. Judgment calls (card payability, long tail, ticket size) live in `data/overrides.json` so they're easy to argue with. Hard drops: collects money instead of spending it, never pays a third party, late-stage, Natural's partners/backers/competitors (`data/exclusions.json`), no source.

## The pipeline
1. **Find leads** (cheap, wide): `python3 -m prospects.yc --since 2025 > data/yc_leads.csv` keyword-filters recent YC batches for agents that order/book/pay in Natural's segments.
2. **Check buying signals**: `python3 -m prospects.jobs <ats-slug>` scans Ashby/Greenhouse/Lever postings for payments/checkout hiring.
3. **Verify** (human or agent, see `RESEARCH-BRIEF.md`): confirm the agent actually pays someone, find the decision-maker, cite sources. One JSON line per company in `data/candidates_*.jsonl`.
4. **Score + render**: `python3 -m prospects.build` writes `out/ranked.csv` and the one-page `out/Natural_First30Days.pdf`.

Leads are not prospects until step 3. No emails are guessed and nothing is sent by this code.
