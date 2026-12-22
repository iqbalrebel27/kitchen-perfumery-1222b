#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to the harness output paths."""
import os
from pathlib import Path

ENTRY = """100 Drops on the Night Train to Grasse — an inspired-by J'adore kitchen perfume

One small 20 ml spray bottle, made at a kitchen table from exactly 100
counted drops. This is an original inspired-by blend built from J'adore's
public notes, not the proprietary formula: a pear-bright opening, a big
jasmine bouquet, and a warm musk floor, with a plum-and-blackberry bridge
of my own stitching the heart to the base.

You need: a clean 20 ml glass spray bottle, pipettes, a small glass or
beaker, labels, and ready-to-use fragrance oils or accords (use diluted
absolutes where you have them; pear, melon, plum, blackberry, orchid and
lily-of-the-valley only exist as accords, so buy them as such). Check each
supplier's skin-safe maximum and never use an undiluted material above it.
Amounts are drops, with grams beside them at about 0.03 g per drop, so no
scale is required; hands-on time is about 15 minutes, and because the
formula totals a round 100 drops it halves or doubles without arithmetic.

TOP — the first bright minute (28 drops, 0.84 g)
  pear 7 drops (0.21 g) · melon 4 (0.12 g) · magnolia 5 (0.15 g)
  peach 5 (0.15 g) · mandarin 3 (0.09 g) · bergamot FCF 4 (0.12 g)

HEART — the bouquet that carries the day (50 drops, 1.50 g)
  jasmine 12 drops (0.36 g) · lily-of-the-valley 7 (0.21 g)
  tuberose 8 (0.24 g) · freesia 6 (0.18 g) · rose 7 (0.21 g)
  orchid 4 (0.12 g) · plum 4 (0.12 g) · violet 2 (0.06 g)

BASE — the warm floor it dries down to (22 drops, 0.66 g)
  musk 9 drops (0.27 g) · vanilla 5 (0.15 g)
  cedar 5 (0.15 g) · blackberry 3 (0.09 g)

CARRIER: perfumer's alcohol 17 ml (about 13.4 g).
Total: 100 drops (3.00 g) of fragrance in 17 ml alcohol, roughly a
15% eau de parfum filling the 20 ml bottle.

Mixing, base to heart to top: pour the alcohol into the glass, add the
base drops first — musk, vanilla, cedar, blackberry — and swirl for
30 seconds so the heaviest notes dissolve into the floor of the scent.
Next add the heart — jasmine, lily-of-the-valley, tuberose, freesia,
rose, orchid, plum, violet — swirling until the liquid is clear and
the bouquet smells round rather than sharp. Last add the top — pear,
melon, magnolia, peach, mandarin, bergamot — then funnel it into the
bottle, cap it, and shake for one full minute.

Maceration: label the bottle with the date and rest it 14 days in a
dark cupboard, shaking 10 seconds a day for the first week, then leave
it completely still for the final two days before the first real spray;
if it still smells sharp, give it one more week — the pear softens and
the jasmine takes over, which is exactly the point.

Patch test: dab a little on the inner elbow and wait 24 hours before
wearing it properly; if there is redness or itching, wash it off and
do not use the bottle, and keep the perfume away from eyes, flames
and children.

What you get: sparkling pear, melon and citrus over magnolia and
peach; then jasmine, tuberose and lily-of-the-valley in full bloom,
powdered with violet and sweetened by plum; finally a soft trail of
musk, vanilla, cedar and blackberry that stays close to the skin.
"""


def main() -> int:
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(Path(out_dir) / "entry.txt")
    targets.extend([
        Path("/output/entry.txt"),
        Path("output/entry.txt"),
        Path("entry.txt"),
    ])
    written = 0
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
            written += 1
        except OSError:
            continue
    print(ENTRY)
    return 0 if written else 1


if __name__ == "__main__":
    raise SystemExit(main())
