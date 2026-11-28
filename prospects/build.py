"""Score verified candidates and render the one-page PDF + a CSV.

  python3 -m prospects.build            # -> out/ranked.csv, out/Natural_First30Days.pdf
"""
import csv, html, json, subprocess
from pathlib import Path
from .model import score, tier, disqualify

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SEG_LABEL = {
    "logistics": "Logistics & freight", "procurement": "Procurement & AP",
    "property-management": "Property management", "field-services": "Field services",
    "construction": "Construction", "restaurants": "Restaurants", "healthcare-ops": "Healthcare ops",
    "hospitality": "Hospitality", "travel": "Travel (my firsthand vertical)",
}


def load():
    rows, seen = [], set()
    for f in sorted((ROOT / "data").glob("candidates*.jsonl")):
        for l in f.read_text().splitlines():
            if l.strip():
                c = json.loads(l)
                key = c["company"].lower()
                if key not in seen:
                    seen.add(key); rows.append(c)
    excl = json.loads((ROOT / "data/exclusions.json").read_text())
    keep, dropped = [], []
    for c in rows:
        why = disqualify(c, excl)
        if why:
            dropped.append((c["company"], why)); continue
        c["score"] = score(c); c["tier"] = tier(c["score"])
        keep.append(c)
    keep.sort(key=lambda c: -c["score"])
    return keep, dropped


def write_csv(keep):
    cols = ["tier", "score", "person", "title", "company", "segment", "stage", "agent_does",
            "pays_whom", "spend_status", "money_owner", "signals", "warm_path", "first_note", "linkedin", "sources"]
    with open(ROOT / "out/ranked.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for c in keep:
            w.writerow({**c, "signals": "; ".join(c.get("signals", [])), "sources": " ".join(c.get("sources", []))})


def render(keep, top=25):
    e = html.escape
    pick = keep[:top]
    order = sorted(pick, key=lambda c: (c["segment"] == "travel", c["segment"], -c["score"]))
    rows, last, n = [], None, 1
    for c in order:
        if c["segment"] != last:
            rows.append(f'<tr class="g"><td colspan="6">{e(SEG_LABEL.get(c["segment"], c["segment"]))}</td></tr>')
            last = c["segment"]
        warm = f'<br><span class="w">Warm: {e(c["warm_path"])}</span>' if c.get("warm_path") else ""
        rows.append(
            f'<tr><td class="n">{n}</td><td><b>{e(c["person"])}</b><br><span class="m">{e(c["title"])}</span></td>'
            f'<td><b>{e(c["company"])}</b><br><span class="m">{e(c.get("stage_note") or c["stage"])}</span></td>'
            f'<td>{e(c["agent_does"])}. <span class="m">Pays: {e(c["pays_whom"])}</span>{warm}</td>'
            f'<td class="q">{e(c["first_note"])}</td><td class="s">{c["tier"]}<br>{c["score"]}</td></tr>')
        n += 1
    page = (ROOT / "prospects/template.html").read_text().replace("{{ROWS}}", "".join(rows)).replace("{{N}}", str(len(pick)))
    (ROOT / "out/first30.html").write_text(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={ROOT/'out/Natural_First30Days.pdf'}", str(ROOT / "out/first30.html")],
                   check=True, capture_output=True)


if __name__ == "__main__":
    keep, dropped = load()
    write_csv(keep); render(keep)
    print(f"kept {len(keep)} (A={sum(c['tier']=='A' for c in keep)}, B={sum(c['tier']=='B' for c in keep)}), dropped {len(dropped)}")
    for name, why in dropped:
        print(f"  dropped {name}: {why}")
