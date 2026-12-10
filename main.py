"""Sauvage at Home: One DIY Recipe - make.fun entry.

Writes one short inspired-by DIY recipe to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters.
"""

import os

# Concentrate formula in drops (20 drops approx 1 ml).
TOP_DROPS = {"Calabrian bergamot FCF": 34}
HEART_DROPS = {"lavender EO": 24, "Sichuan pepper EO": 6, "star anise EO": 2}
BASE_DROPS = {"ambroxan 10% in DPG": 26, "vanillin 10% in DPG": 8}

CONCENTRATE_ML = 5.0
ALCOHOL_ML = 25.0

ENTRY = """Sauvage-inspired DIY (original, not the commercial formula) - 30ml, 16.7% parfum
Materials (100 drops concentrate ~5.0ml; 20 drops~1ml): Top: Calabrian bergamot FCF 34 drops. Heart: lavender EO 24, Sichuan pepper EO 6, star anise EO 2 (potent, keep low). Base: ambroxan 10% in DPG 26, vanillin 10% in DPG 8. Total 34+32+34=100.
Mix: Ventilate, no flame nearby. Measure drops with pipettes into a glass vial: base first, then heart, then top; swirl 1 min. Rest concentrate dark 48h. Add 25ml perfumer's alcohol: 5ml+25ml=30ml at 16.7%. Cap; label date/ingredients.
Macerate: dark/cool 3 weeks; shake gently daily week 1, then every 2-3 days. Optional: chill 24h, coffee-filter into spray bottle, rest 48h more.
Safety: Alcohol is flammable - keep from stove/candles/children, ventilate, wash hands, avoid eyes. Patch-test 1 spray inner elbow, wait 24h; stop if red/itchy, never on broken skin. Bergamot FCF avoids regular bergamot sun-sensitivity. Store dark/cool/upright; use within 12 months."""


def check_entry():
    top = sum(TOP_DROPS.values())
    heart = sum(HEART_DROPS.values())
    base = sum(BASE_DROPS.values())
    assert top + heart + base == 100, "drops must sum to 100"
    assert (top, heart, base) == (34, 32, 34), "architecture balance 34/32/34"
    assert abs((top + heart + base) / 20 - CONCENTRATE_ML) < 1e-9, "20 drops = 1 ml"
    total_ml = CONCENTRATE_ML + ALCOHOL_ML
    concentration = CONCENTRATE_ML / total_ml * 100
    assert total_ml == 30.0
    assert abs(concentration - 16.6667) < 0.01
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.isascii(), "plain ASCII so char and byte counts agree"
    assert len(ENTRY.encode("utf-8")) == len(ENTRY)
    for phrase in ("bergamot", "Sichuan pepper", "lavender", "star anise",
                   "ambroxan", "vanillin", "Patch-test", "flammable",
                   "Macerate", "16.7%"):
        assert phrase in ENTRY, phrase


def main():
    check_entry()
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
