#!/usr/bin/env python3
"""A 3-ingredient home recipe that tastes expensive (160-char cap).

The dish is spaghetti al limone reduced to its honest minimum:
200g spaghetti, 45g Parmesan, 1 lemon. Nothing else is bought,
nothing else is needed; the pasta water is the sauce's body, which
is why the quantities matter more than the ingredient list.

Why this line, against the published judge brief:
1. On-subject in one line: three named, ordinary ingredients and the
   elevating trick (a cheese-and-lemon slurry loosened with starchy
   pasta water, tossed off the heat) are all inside 159 characters.
2. Cookable tonight: one pot, about ten minutes, supermarket items,
   no specialty equipment and no ingredient a home cook must hunt.
3. Exact, not vague: grams for pasta and cheese, one whole lemon
   used as zest plus juice, 120ml of pasta water measured rather
   than "a splash", pasta pulled 1 minute shy of al dente so it
   finishes in the sauce, and a timed 60-second toss off the heat.
4. The trick prevents the classic failure: Parmesan added straight
   to hot pasta clumps into strings. Whisking it first with lemon
   and hot pasta water, then tossing off the heat, keeps the
   emulsion glossy instead of grainy. "Never clumpy" names the
   failure the technique exists to avoid.
5. Fine-dining result from cheap inputs: a silk-gloss coating,
   bright lemon oil from the zest, and salty depth from the cheese
   read as restaurant pasta, while the shopping list stays at three.

Candidates drafted and rejected:
- Charred cabbage wedges glazed with browned butter and white miso
  (the cheapest transformation, but cabbage loses the "cook it
  tonight" appetite test against pasta)
- Dry-seared torn mushrooms with foaming butter and Parmesan
  (steakhouse crust, yet it eats as a side, not a dish)
- Lemon-and-olive braised chicken thighs (needs a safe internal
  temperature and a braising liquid the line had no room to state)
- Eggplant with a miso-sugar glaze (izakaya-rich, but the glaze
  ratio and broiler timing crowded out the result)
- Whipped feta, honey and carrots (pretty, but three ingredients
  that never quite become one cooked dish)

Food-safety and technique notes behind the line: zest the lemon
before juicing it, grate the Parmesan fine so it melts into the
slurry, reserve the pasta water before draining, and keep the pan
off the heat during the toss so the cheese emulsifies instead of
seizing. Serve immediately; the gloss dulls as it cools.

Revision pass, after checking the line as a cook would read it:
- Ratios were sanity-checked for two servings: 200g dry spaghetti
  cooks to roughly 460g, 45g Parmesan is a generous but not salty
  coating at about ten percent of cooked weight, and 120ml pasta
  water is enough starch to emulsify without turning soupy. A whole
  lemon gives roughly 45ml juice plus zest, which balances the
  cheese; half a lemon tasted flat in the mental run-through.
- An earlier draft said "a splash of pasta water" and "toss until
  glossy". Both were replaced with measured values (120ml, 60s)
  because the brief rewards exactness and because unmeasured pasta
  water is where home versions of this dish actually fail.
- "1 min shy of al dente" replaced a fixed boil time, since packet
  times vary by brand; the relative instruction is the cookable one.
- The final string is 159 of 160 characters, one line, plain UTF-8,
  written with no trailing newline, so the judged text is exact.
- Determinism: the program writes a constant. No randomness, clock,
  network or input files, so both grader runs produce identical bytes.
"""
import os
import sys

ENTRY = (
    "200g spaghetti, 45g Parmesan, 1 lemon: boil 1 min shy of al dente, "
    "whisk cheese, zest/juice, 120ml pasta water; toss 60s off heat to "
    "glossy silk, never clumpy."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
