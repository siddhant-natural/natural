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

## Results (run 2026-11-27)

30 companies qualified after verification; top 25 below (full list in `out/ranked.csv`, one-pager in `out/Natural_First30Days.pdf`).

| # | Fit | Person | Company | Segment | What the agent pays for | First note |
|---|---|---|---|---|---|---|
| 1 | A 85 | Michael Gulmann, Founder & CEO | Otto | travel | Airlines, hotels, car rental companies | Michael, Otto booking flights, hotels and now cars for unmanaged travelers is where corporate-card limits matter. Could Natural hold the card for Otto? |
| 2 | A 83 | Furman Haynes, Co-founder | WorkHero | field-services | Permit offices (permit fees) and equipment/parts suppliers | Hi Furman, pulling permits for HVAC shops means paying city fees. Does your agent pay those itself, or still wait on the owner's card? |
| 3 | A 83 | Vlad Keil, Founder & CEO | Lio | procurement | Suppliers / vendors (enterprise purchases) | Hi Vlad, your agents execute purchases on the open web. When a vendor only takes cards, how does Lio pay without exposing the company card? |
| 4 | A 83 | Manik Gupta, Co-founder & CEO | Voyage Labs | travel | Airlines, hotels, experience suppliers | Manik, Atlas booking over iMessage is great UX. Approving each charge in that same thread is my one-tap ask. Worth 15 minutes? |
| 5 | A 82 | Rishi Laddha, Founder/CEO | Waybill | procurement | Component suppliers/distributors, freight forwarders, customs brokers | Hi Rishi, 'approve the payment' as Waybill's one human step is exactly the moment my agent wallet is built around. How do you pay suppliers? |
| 6 | A 81 | Lodovico Benvenuti, Founder/CEO | Trellis | property-management | Supply vendors, cleaners, maintenance vendors | Hi Lodovico, Trellis agents ordering supplies and dispatching vendors is impressive. When the agent pays that vendor, whose card does it use? |
| 7 | A 80 | Mike Fridgen, CEO | Vayo | travel | Hotels, airlines, restaurants, OTAs | Mike, saw Vayo only books where suppliers allow agents. Natural lets the agent pay with the traveler's approved card, capped per booking. Compare notes? |
| 8 | A 79 | Tom Romary, Co-founder & CEO | BizTrip AI | travel | Airlines and hotels (via Sabre/GDS) | Tom, BizTrip booking inside corporate policy is the right wedge. Natural adds the payment side: company card vault, per-trip limits, approval over threshold. |
| 9 | A 76 | Yves Bauer, Co-founder & co-CEO | Procure Ai | procurement | Suppliers on spot buys / tail spend | Hi Yves, spot buys are where agents meet a checkout page. When your agent wins a tail-spend deal, how does it actually pay the supplier? |
| 10 | A 72 | Eldar Sadikov, Co-founder & CEO | Field Materials | construction | Construction material suppliers and warehouses | Hi Eldar, your agents now place replenishment orders for contractors. When a supplier wants a card on the spot, how does the agent pay? |
| 11 | A 71 | Ishaan Makkar, Founder/CEO | Hexa | procurement | Vendors/suppliers | Hi Ishaan, Hexa running shortage-to-PO end to end is impressive. When the best vendor only takes cards, can the agent close the order? |
| 12 | A 71 | Abhimanyu Yadav, Founder/CEO | Trelium | procurement | Suppliers via email and supplier portals | Hi Abhimanyu, saw Trelium submitting POs to suppliers for PromoPlace. Do supplier portals ever ask the agent to pay by card? |
| 13 | A 70 | Leila Clark, Founder | Stardrift | travel | Airlines, hotels (planned in-app booking) | Leila, saw Stardrift's book button still hands off to airline sites. Natural lets the agent pay in-app with the flyer's approved card. Chat? |
| 14 | B 69 | Cameron Kuperman, Founder/CEO | Shire Intelligence | restaurants | Restaurant suppliers | Hi Cameron, Shire ordering supplies on its own is the part I'm most curious about. How will the agent pay vendors safely? |
| 15 | B 69 | Douglas Solberg, Founder/CEO | Zaplar | hospitality | External event vendors | Hi Douglas, Zaplar booking outside vendors for hotel events is a neat edge. Does the one-click staff approval include paying the vendor? |
| 16 | B 67 | Aakar Khanna, Founder/CEO | Marble | restaurants | Food suppliers/distributors (e.g. produce vendors) | Hi Aakar, congrats on the Contrary round. Remy approving supplier orders is great. Is paying that supplier the next thing it automates? |
| 17 | B 67 | Christopher Ruaño, Founder/CEO | LinkLane | logistics | Truck carriers | Hi Christopher, paying the carrier the instant delivery confirms is a bold promise. How does the agent actually move that money today? |
| 18 | B 66 | Pratham Bansal, Founder/CEO | Lanesurf | logistics | Carriers (booked on broker's behalf) | Hi Pratham, booking a load by calling 96 carriers at once is wild. After the truck is booked, could agents handle quick pay too? |
| 19 | B 66 | Maex Ament, Co-founder | Causa Prima | procurement | Suppliers (early payment of invoices on the buyer's behalf) | Hi Maex, love that your agents release supplier payments after negotiating the discount. How do buyers set the ceiling an agent can pay without review? |
| 20 | B 66 | Anthony Sardain, Founder & CEO | Cavela | procurement | Overseas manufacturers / factories (samples and production orders) | Hi Anthony, your agents take brands from quote to warehouse. How do you handle paying factories for samples without a person approving each charge? |
| 21 | B 66 | Joseph Jacob, Founder/CEO | burnt | procurement | Food suppliers via vendor portals | Hi JJ, Burnt ordering through vendor portals caught my eye. Those portals often want a card at checkout. How do your agents handle it? |
| 22 | B 63 | Nitin Jayakrishnan, Co-founder & CEO | Freehand | logistics | Carriers and logistics vendors (freight payment / payment orchestration agent) | Hi Nitin, your agents pay carriers after auditing bills. How do you cap what an agent can release per invoice before a human signs off? |
| 23 | B 62 | Alex Tung, Founder/CEO | Whitespace | procurement | Distributors' suppliers/vendors | Hi Alex, Whitespace raising POs while buyers approve exceptions is slick. Any plans for the agent to pay vendors within limits buyers set? |
| 24 | B 61 | Eshani Mehta, Founder | Lumari | procurement | Direct-materials suppliers | Hi Eshani, holding an invoice 12% over the PO is a great guardrail. Have customers asked for agents to pay small suppliers directly? |
| 25 | B 58 | Silvestre Jara Montes, Co-founder & CEO | Traza | procurement | Suppliers / vendors | Hi Silvestre, love the approve-above-threshold design. That's exactly the payment moment I built for. How do your agents pay vendors under the limit? |

## The pipeline
1. **Find leads** (cheap, wide): `python3 -m prospects.yc --since 2025 > data/yc_leads.csv` keyword-filters recent YC batches for agents that order/book/pay in Natural's segments.
2. **Check buying signals**: `python3 -m prospects.jobs <ats-slug>` scans Ashby/Greenhouse/Lever postings for payments/checkout hiring.
3. **Verify** (human or agent, see `RESEARCH-BRIEF.md`): confirm the agent actually pays someone, find the decision-maker, cite sources. One JSON line per company in `data/candidates_*.jsonl`.
4. **Score + render**: `python3 -m prospects.build` writes `out/ranked.csv` and the one-page `out/Natural_First30Days.pdf`.

Leads are not prospects until step 3. No emails are guessed and nothing is sent by this code.
