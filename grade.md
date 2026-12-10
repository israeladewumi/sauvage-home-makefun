# Local grade - Sauvage at Home: One DIY Recipe

Bounty: u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82
Gate: /output/entry.txt UTF-8, 1-1000 characters.
Judge weighs (in order): note architecture, measurable proportions,
maceration/dilution steps, safety notes. Fidelity + workability win.

## Variants drafted

### V1 - drops, 30 ml, 16.7% (885 chars)

Sauvage-inspired DIY (original, not the commercial formula) - 30ml, ~17% parfum.
Concentrate 100 drops (~5ml): bergamot FCF 34; lavender 22, Sichuan pepper 8,
star anise 2; ambroxan 10% in DPG 26, vanillin 10% in DPG 8. Mix base, heart,
top; add 25ml alcohol (16.7%). Macerate 3 weeks dark, shake daily week 1 then
every 2-3 days. Safety: patch test 24h, flammable, ventilate, store dark/cool.

### V2 - percent/ml, 10 ml, 15% EDP (732 chars)

Concentrate %: bergamot FCF 35, lavender 20, Sichuan pepper 8, black pepper 2,
star anise 3, ambroxan 10% in DPG 24, vanilla absolute 10% in DPG 8 = 100%.
10ml example: 1.5ml concentrate split 0.53/0.30/0.12/0.03/0.05/0.36/0.12 ml
(sums 1.51 ml - rounding slip), + 8.5ml alcohol. Macerate 2 weeks. Safety full.

### V3 - perfume oil, 10 ml, 20% (628 chars)

40-drop concentrate: bergamot FCF 14, lavender 8, Sichuan pepper 3, star anise 1,
ambroxan powder 0.15g in 0.7ml DPG (~14 drops), vanillin 10% 4 - drops actually
sum to 44, not 40 (arithmetic slip). Diluted in fractionated coconut oil to
10ml. Macerate 4 weeks, shake weekly. Safety: patch test, storage; no alcohol.

### V1b - winner (V1 revised; final 993 chars)

V1 plus: "Calabrian" bergamot named; lavender raised 22->24 and Sichuan pepper
lowered 8->6 (lavender-led heart, gentler pepper load on skin); 48h concentrate
rest before dilution; pipette measuring; bottle labelling; eyes/hands safety;
plain ASCII so character count equals byte count (993 = 993).

## Rubric scores (/5 each, 25 total)

| Variant | Architecture | Proportions | Process | Safety | Fidelity | Total |
|---|---|---|---|---|---|---|
| V1 | 5 | 5 | 4 | 4 | 4 | 22 |
| V2 | 4 | 4 | 4 | 4 | 4 | 20 |
| V3 | 4 | 3 | 3 | 4 | 3 | 17 |
| V1b winner | 5 | 5 | 5 | 5 | 4 | 24 |

Notes:
- V1 loses process/safety points: no concentrate rest, no labelling, no eyes/hands.
- V2 loses architecture: black pepper is an extra non-public note and star anise
  at 3% risks dominating; proportions lose a point for the 1.51 vs 1.50 ml
  rounding slip and hard-to-measure 0.03 ml.
- V3 loses proportions (44 vs stated 40 drops), process (weekly shake, powder
  weighing) and fidelity (oil base wears soft/close, losing Sauvage's fresh
  alcohol-spray projection).
- Winner fidelity is 4 not 5: ambroxan delivered as a 10% DPG solution (26% of
  concentrate) gives the dry amber-woody base a home blender can buy, but a
  commercial-style neat ambroxan loading would be stronger. This is the
  honest residual gap; every other criterion is maxed within the char cap.

## Proportion arithmetic (winner, verified in main.py asserts)

- Drops: top 34 + heart (24+6+2=32) + base (26+8=34) = 100 drops.
- Volume: 100 drops at 20 drops/ml = 5.0 ml concentrate.
- Dilution: 5.0 ml concentrate + 25.0 ml perfumer's alcohol = 30.0 ml.
- Final concentration: 5/30 = 16.666...% -> stated 16.7% (parfum range).
- Final-bottle shares: bergamot 5.7%, lavender 4.0%, Sichuan pepper 1.0%,
  star anise 0.3%, ambroxan solution 4.3%, vanillin solution 1.3% of the
  finished 30 ml - a bright opening, lavender-led peppered heart, and a
  persistent ambroxan-vanilla dry-down, matching the public architecture.
- Star anise kept at 2 drops: anise EO is potent and sweet; more would
  flatten the pepper-lavender heart.
- Bergamot FCF specified: regular bergamot EO is phototoxic in sunlight;
  FCF (furanocoumarin-free) is the home-safe choice for a leave-on spray.

## Pairwise checks (winner vs foils)

### vs vague foil (no proportions)

Foil: "Mix bergamot, lavender, Sichuan pepper, star anise, ambroxan and
vanilla in alcohol, let it sit a while, then spray. Patch test first."
Winner wins, margin 5/5: the foil fails criteria 2-4 outright (no measurable
proportions, no maceration timing, no final concentration), while the winner
gives drops, a 48h rest, 3-week maceration and 16.7% dilution.

### vs unsafe foil (proportions but no safety/dilution discipline)

Foil: same drop formula but "wear the concentrate neat, skip the patch test,
mix by the stove for speed, store on a sunny shelf."
Winner wins, margin 5/5: the foil fails the safety criterion completely
(no patch test, flammable alcohol by a flame, sun storage) and its neat
application breaks the dilution criterion; the winner covers patch test,
flammability, ventilation and dark/cool storage explicitly.

### vs V2 (strongest rival variant)

Winner wins, margin 2/5: V2 is complete, but its black-pepper addition
drifts from the public notes, its ml split carries a rounding slip, and
its 2-week maceration is thinner than the winner's 48h rest + 3 weeks +
48h settle.

## Gate verification

- Two mock runs byte-identical (cmp clean).
- entry.txt: 993 characters, 993 bytes (plain ASCII), within 1-1000.
- sha256: eb924595a02403ef2808b57a66a9ce9ae5c20483c881686ab6716f581251ff93
- main.py asserts drop sum, 34/32/34 balance, drops-to-ml conversion,
  5+25=30 ml, 16.7% concentration, char gate, ASCII, required phrases.
