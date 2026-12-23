"""Kitchen perfumery: an inspired-by Santal 33 style formula.

This is an original home-blending approximation built around the same
architecture (creamy sandalwood materials, cardamom lift, violet/iris
powder, dry papyrus-cedar woods, a whisper of leather, clean musk). It is
not the commercial formula and makes no claim to reproduce it exactly.

The script scales a 10 g concentrate, works out a 20% dilution for a
30 ml bottle, and writes the full recipe with maceration and patch-test
instructions to entry.txt.
"""

import os
import sys

# (ingredient, grams in a 10 g concentrate, role)
CONCENTRATE = [
    ("Iso E Super", 3.20, "velvety woody-amber backbone"),
    ("Javanol", 1.80, "creamy sandalwood heart"),
    ("Sandalore", 1.00, "soft sandalwood support"),
    ("Ambroxan (10% in DPG)", 1.20, "dry amber warmth"),
    ("Cedarwood Virginia oil", 0.80, "dry pencil-shaving wood"),
    ("Papyrus oil (or Cypriol)", 0.40, "papery, leathery dryness"),
    ("Ethylene brassylate", 0.70, "clean skin musk"),
    ("Cardamom CO2 extract", 0.35, "green spicy opening"),
    ("Iris butter (15% irones)", 0.30, "powdery violet-iris veil"),
    ("Violet leaf absolute (10% in DPG)", 0.15, "green leafy snap"),
    ("Isobutyl quinoline (1% in DPG)", 0.10, "leather shadow, trace only"),
]
TARGET_CONCENTRATE_G = 10.00
BOTTLE_ML = 30
DILUTION = 0.20  # 20% eau de parfum strength
ETHANOL_DENSITY = 0.79  # g/ml, perfumer's alcohol approx.


def concentrate_total():
    return round(sum(grams for _, grams, _ in CONCENTRATE), 4)


def dilution_plan():
    concentrate_g = BOTTLE_ML * DILUTION
    alcohol_ml = BOTTLE_ML * (1 - DILUTION)
    alcohol_g = alcohol_ml * ETHANOL_DENSITY
    return concentrate_g, alcohol_ml, alcohol_g


def render_recipe():
    total = concentrate_total()
    concentrate_g, alcohol_ml, alcohol_g = dilution_plan()
    scale = concentrate_g / total

    lines = []
    lines.append("INSPIRED-BY SANTAL 33 - KITCHEN PERFUMERY FORMULA")
    lines.append("An original home blend in the same style; not the commercial formula.")
    lines.append("")
    lines.append(f"STEP 1 - CONCENTRATE (makes {total:.2f} g)")
    lines.append("Weigh on a 0.01 g scale, in this order, into a clean glass vial:")
    for name, grams, role in CONCENTRATE:
        pct = grams / total * 100
        lines.append(f"  {name:<38} {grams:5.2f} g  ({pct:4.1f}%)  {role}")
    lines.append("Warm the vial in a hand-hot water bath for 2 minutes and swirl")
    lines.append("until the iris butter and musks fully dissolve. Never heat over flame.")
    lines.append("")
    lines.append(f"STEP 2 - DILUTION ({BOTTLE_ML} ml bottle at {int(DILUTION * 100)}%)")
    lines.append(f"  Concentrate: {concentrate_g:.1f} g of the blend above")
    lines.append(f"  Perfumer's alcohol (96% ethanol, denatured for cosmetics):")
    lines.append(f"    {alcohol_ml:.0f} ml, about {alcohol_g:.1f} g")
    lines.append("Add alcohol to the concentrate, cap tightly, shake gently for 30 seconds.")
    lines.append(f"(To use the whole {total:.0f} g concentrate instead, scale every line")
    lines.append(f" by {scale:.2f} for one bottle, or add {total / DILUTION - total:.0f} g alcohol")
    lines.append(f" for a {total / DILUTION:.0f} g batch at the same strength.)")
    lines.append("")
    lines.append("STEP 3 - MACERATION")
    lines.append("Rest the capped bottle in a dark cupboard at room temperature.")
    lines.append("Shake once a day for the first week, then leave it alone.")
    lines.append("Smell on a paper strip at day 7 (sharp, green), day 21 (woods")
    lines.append("rounding out) and day 42 (the creamy sandalwood settles).")
    lines.append("Four to six weeks is the sweet spot; longer only softens the top.")
    lines.append("")
    lines.append("STEP 4 - PATCH TEST AND SAFETY")
    lines.append("Before wearing: spray once on the inner forearm, wait 24 hours,")
    lines.append("and do not use it if redness, itching or burning appears.")
    lines.append("Keep the leather material at the trace level written above;")
    lines.append("more is harsh and harder on skin. Avoid eyes, broken skin and")
    lines.append("sun-exposed skin right after spraying. Keep away from flames:")
    lines.append("the finished spray is flammable. For personal use only.")
    lines.append("")
    lines.append("WEARING NOTES")
    lines.append("Expect a green cardamom-violet opening, a creamy sandalwood and")
    lines.append("iris heart, and a dry papyrus-cedar-leather trail over clean musk.")
    lines.append("Two sprays last a workday on fabric; skin wears it softer.")
    lines.append("Store the bottle upright, away from bathroom steam and sunlight.")
    return "\n".join(lines)


def main():
    total = concentrate_total()
    if abs(total - TARGET_CONCENTRATE_G) > 0.001:
        print(f"Concentrate sums to {total} g, expected {TARGET_CONCENTRATE_G} g.",
              file=sys.stderr)
        return 1

    recipe = render_recipe()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(recipe + "\n")
    os.chmod(path, 0o644)

    print(recipe)
    return 0


if __name__ == "__main__":
    sys.exit(main())
