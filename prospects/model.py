"""The fit model: who is an agent builder Natural can actually win.

Natural = agents SPENDING money (card vault, per-purchase approval, limits).
A good prospect's agent does real work for a business and gets stuck at the
moment it must pay a third party that takes cards.

Each candidate is a dict (one JSON line in data/candidates.jsonl). Fields:
  company, domain, person, title, linkedin, segment,
  agent_does        what the agent does, one line
  pays_whom         the third party the agent pays (supplier, permit office...)
  spend_status      "live" | "planned" | "none"     (agent pays a third party?)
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
    "spend": {"live": 30, "planned": 15, "none": 0},
    "money_owner": {"business": 15, "consumer": 8},
    "stage": {"pre-seed": 15, "seed": 15, "series-a": 15, "series-b": 8, "later": 0},
    "in_house_payments": {"no": 10, "unknown": 5, "yes": 0},
    "signals": {"hiring_payments": 10, "community_pain": 8, "launch_recent": 6, "yc_recent": 5},
}
SIGNAL_CAP = 10
WARM_PATH = 5
TIERS = [(70, "A"), (50, "B"), (0, "C")]


def segment_points(seg):
    if seg in CORE_SEGMENTS:
        return 15
    if seg in STORY_SEGMENTS:
        return 8
    return 4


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
    s = WEIGHTS["spend"].get(c.get("spend_status"), 0)
    s += WEIGHTS["money_owner"].get(c.get("money_owner"), 0)
    s += segment_points(c.get("segment", ""))
    s += WEIGHTS["stage"].get(c.get("stage"), 0)
    s += WEIGHTS["in_house_payments"].get(c.get("in_house_payments", "unknown"), 5)
    s += min(SIGNAL_CAP, max([WEIGHTS["signals"].get(x, 0) for x in c.get("signals", [])] or [0]))
    s += WARM_PATH if c.get("warm_path") else 0
    return s


def tier(points):
    return next(t for cut, t in TIERS if points >= cut)
