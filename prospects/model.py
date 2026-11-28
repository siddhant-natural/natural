"""The fit model: who is an agent builder Natural can actually win.

THESIS: Natural is the company card for AI employees.
TEST:   "If a person did this agent's job, would the company hand them a card?"

Why (economics, not vibes):
 1. Delegated spending needs controls (principal-agent problem). Business money > consumer money.
 2. A workflow is only as autonomous as its last manual step (weakest link / O-ring).
    The best buyer has automated everything except paying.
 3. Cards win on the long tail. Big suppliers sell on net-30 invoices (trade credit);
    small, scattered sellers (permits, hotels, parts shops) take cards.
 4. Make vs buy: issuing, compliance, fraud and PCI are not a seed startup's product.


Natural = agents SPENDING money (card vault, per-purchase approval, limits).
A good prospect's agent does real work for a business and gets stuck at the
moment it must pay a third party that takes cards.

Each candidate is a dict (one JSON line in data/candidates.jsonl). Fields:
  company, domain, person, title, linkedin, segment,
  agent_does        what the agent does, one line
  pays_whom         the third party the agent pays (supplier, permit office...)
  spend_status      "live" | "planned" | "none"     (agent pays a third party?)
  pays_by_card      "yes" | "unknown" | "no"       (is that payment card-payable? Natural is a card product;
                                                   net-30 invoices paid by the customer's AP team are "no")
  counterparties    "long_tail" | "mixed" | "concentrated"   (many small sellers vs a few big suppliers)
  ticket            "many_small" | "mixed" | "few_large"    (payment size and frequency)
  pay_is_last_step  true if paying is the one step still done by a human (tie-break)
  direction         "spend" | "collect" | "both"
  money_owner       "business" | "consumer"
  stage             "pre-seed" | "seed" | "series-a" | "series-b" | "later"
  in_house_payments "no" | "yes" | "unknown"
  signals           list of: "hiring_payments", "community_pain", "yc_recent", "launch_recent"
  warm_path         text or "" (shared investor, TrustPixel contact...)
  first_note        <= 25 words
  sources           list of URLs proving the person AND the product
"""

# Natural's own design-partner verticals (natural.com, Nov 2026)
CORE_SEGMENTS = {"logistics", "procurement", "property-management", "field-services",
                 "construction", "restaurants", "healthcare-ops", "hospitality"}
STORY_SEGMENTS = {"travel"}   # Siddhant's firsthand vertical

WEIGHTS = {
    # (spend_status, pays_by_card) -> points. Natural only helps where the agent pays by card.
    "spend": {("live", "yes"): 25, ("live", "unknown"): 18, ("live", "no"): 8,
              ("planned", "yes"): 15, ("planned", "unknown"): 10, ("planned", "no"): 4},
    "counterparties": {"long_tail": 10, "mixed": 5, "concentrated": 0},
    "ticket": {"many_small": 10, "mixed": 5, "few_large": 0},
    "money_owner": {"business": 15, "consumer": 8},
    "stage": {"pre-seed": 10, "seed": 10, "series-a": 10, "series-b": 5, "later": 0},
    "in_house_payments": {"no": 5, "unknown": 3, "yes": 0},
    "signals": {"hiring_payments": 10, "community_pain": 8, "launch_recent": 6, "yc_recent": 5},
}
SIGNAL_CAP = 10
WARM_PATH = 5
TIERS = [(70, "A"), (50, "B"), (0, "C")]


def segment_points(seg):
    if seg in CORE_SEGMENTS:
        return 10
    if seg in STORY_SEGMENTS:
        return 6
    return 2


def disqualify(c, exclusions):
    """Return a reason string if the candidate must be dropped, else ''."""
    name = c.get("company", "").lower()
    for group, names in exclusions.items():
        if name in {n.lower() for n in names}:
            return f"excluded: {group}"
    if c.get("direction") == "collect":
        return "collects money, doesn't spend (not Natural's product)"
    if c.get("spend_status") == "none":
        return "agent never pays a third party"
    if c.get("stage") == "later":
        return "too late-stage (builds payments in-house)"
    if not c.get("sources"):
        return "no source"
    return ""


def score(c):
    s = WEIGHTS["spend"].get((c.get("spend_status"), c.get("pays_by_card", "unknown")), 0)
    s += WEIGHTS["counterparties"].get(c.get("counterparties", "mixed"), 5)
    s += WEIGHTS["ticket"].get(c.get("ticket", "mixed"), 5)
    s += WEIGHTS["money_owner"].get(c.get("money_owner"), 0)
    s += segment_points(c.get("segment", ""))
    s += WEIGHTS["stage"].get(c.get("stage"), 0)
    s += WEIGHTS["in_house_payments"].get(c.get("in_house_payments", "unknown"), 3)
    s += min(SIGNAL_CAP, max([WEIGHTS["signals"].get(x, 0) for x in c.get("signals", [])] or [0]))
    s += WARM_PATH if is_warm(c.get("warm_path", "")) else 0
    return s


def is_warm(text):
    """Every YC company shares YC with Natural, so YC alone is not a warm path."""
    t = text.strip().lower()
    return bool(t) and not t.startswith("yc")


def tier(points):
    return next(t for cut, t in TIERS if points >= cut)
