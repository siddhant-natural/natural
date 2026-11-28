"""Source 1: YC companies whose agents look like they pay third parties.

Uses the open YC directory mirror (yc-oss.github.io/api). Keyword-filters
recent batches for agent companies in Natural's segments and writes a
lead file for a human/agent to verify. Leads are NOT prospects until verified.

  python3 -m prospects.yc --since 2025 > data/yc_leads.csv
"""
import argparse, csv, json, re, sys
from .net import fetch
from pathlib import Path

URL = "https://yc-oss.github.io/api/companies/all.json"
CACHE = Path(".cache/yc_all.json")

AGENT = re.compile(r"\b(ai agents?|agentic|autonomous|ai (employee|worker|assistant|coworker))\b", re.I)
PAYS = re.compile(r"\b(order(s|ing)?|purchas\w*|procure\w*|book(s|ing)?|pay(s|ing|ments?)?|invoice\w*|vendor\w*|supplier\w*|checkout|reorder\w*|dispatch\w*|permit\w*)\b", re.I)
SEGMENTS = {
    "logistics": r"freight|logistic|trucking|shipping|carrier|warehouse|supply chain",
    "procurement": r"procure|purchas|sourcing|supplier|spend management|accounts payable|\bap\b",
    "property-management": r"property manag|landlord|tenant|maintenance request|real estate operat",
    "field-services": r"field service|hvac|plumb|home service|contractor|technician",
    "construction": r"construction|builder|subcontract",
    "restaurants": r"restaurant|food service|kitchen|hospitality",
    "healthcare-ops": r"clinic|practice management|medical supplies|healthcare operations",
    "travel": r"travel|flight|hotel|trip|itinerar",
}
YEAR = re.compile(r"(20\d\d)")


def load():
    if not CACHE.exists():
        CACHE.parent.mkdir(exist_ok=True)
        CACHE.write_bytes(fetch(URL, 90))
    return json.loads(CACHE.read_text())


def leads(since):
    for c in load():
        m = YEAR.search(c.get("batch") or "")
        if not m or int(m.group(1)) < since or c.get("status") not in ("Active", None):
            continue
        text = f"{c.get('one_liner','')} {c.get('long_description','')}"
        if not (AGENT.search(text) and PAYS.search(text)):
            continue
        seg = next((s for s, rx in SEGMENTS.items() if re.search(rx, text, re.I)), "")
        if not seg:
            continue
        yield {"company": c["name"], "domain": c.get("website", ""), "batch": c.get("batch"),
               "segment": seg, "team_size": c.get("team_size"), "hiring": c.get("isHiring"),
               "one_liner": c.get("one_liner", ""), "yc_url": c.get("url", "")}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", type=int, default=2025)
    a = ap.parse_args()
    rows = list(leads(a.since))
    w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]) if rows else ["company"])
    w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} leads", file=sys.stderr)
