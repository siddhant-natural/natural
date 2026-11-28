"""Score verified candidates and render the one-page PDF + a CSV.

  python3 -m prospects.build            # -> out/ranked.csv, out/Natural_First30Days.pdf
"""
import csv, html, json, subprocess
from pathlib import Path
from .model import score, tier, disqualify, is_warm

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SEG_LABEL = {
    "logistics": "Logistics & freight", "procurement": "Procurement & AP",
    "property-management": "Property management", "field-services": "Field services",
    "construction": "Construction", "restaurants": "Restaurants", "healthcare-ops": "Healthcare ops",
    "hospitality": "Hospitality", "travel": "Travel (my firsthand vertical)",
}


VERIFIED = 0


def load():
    global VERIFIED
    rows, seen = [], set()
    for f in sorted((ROOT / "data").glob("candidates*.jsonl")):
        for l in f.read_text().splitlines():
            if l.strip():
                c = json.loads(l)
                key = c["company"].lower()
                if key not in seen:
                    seen.add(key); rows.append(c)
    VERIFIED = len(rows)
    excl = json.loads((ROOT / "data/exclusions.json").read_text())
    over = json.loads((ROOT / "data/overrides.json").read_text())
    for c in rows:
        c.update(over.get(c["company"], {}))
    keep, dropped = [], []
    for c in rows:
        why = disqualify(c, excl)
        if why:
            dropped.append((c["company"], why)); continue
        c["score"] = score(c); c["tier"] = tier(c["score"])
        keep.append(c)
    keep.sort(key=lambda c: (-c["score"], not c.get("pay_is_last_step")))
    return keep, dropped


def write_csv(keep):
    cols = ["tier", "score", "person", "title", "company", "segment", "stage", "agent_does",
            "pays_whom", "spend_status", "money_owner", "signals", "warm_path", "first_note", "linkedin", "sources"]
    with open(ROOT / "out/ranked.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for c in keep:
            w.writerow({**c, "signals": "; ".join(c.get("signals", [])), "sources": " ".join(c.get("sources", []))})


def cut(t, n):
    t = (t or "").strip().rstrip(".")
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:(") + "…"


def render(keep, top=25):
    e = html.escape
    pick = keep[:top]
    order = sorted(pick, key=lambda c: (c["segment"] == "travel", c["segment"], -c["score"]))
    rows, last, n = [], None, 1
    for c in order:
        if c["segment"] != last:
            rows.append(f'<tr class="g"><td colspan="6">{e(SEG_LABEL.get(c["segment"], c["segment"]))}</td></tr>')
            last = c["segment"]
        warm = f'<br><span class="w">Warm: {e(cut(c["warm_path"], 80))}</span>' if is_warm(c.get("warm_path", "")) else ""
        rows.append(
            f'<tr><td class="n">{n}</td><td><b>{e(c["person"])}</b><br><span class="m">{e(c["title"])}</span></td>'
            f'<td><b>{e(c["company"])}</b><br><span class="m">{e(cut(c.get("stage_note") or c["stage"], 34))}</span></td>'
            f'<td>{e(cut(c["agent_does"], 140))} <span class="m">Pays: {e(cut(c["pays_whom"], 50))}</span>{warm}</td>'
            f'<td class="q">{e(c["first_note"])}</td><td class="s">{c["tier"]}<br>{c["score"]}</td></tr>')
        n += 1
    page = (ROOT / "prospects/template.html").read_text().replace("{{ROWS}}", "".join(rows)).replace("{{N}}", str(len(pick))).replace("{{VERIFIED}}", str(VERIFIED)).replace("{{TOPA}}", str(sum(c["tier"] == "A" for c in pick)))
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
