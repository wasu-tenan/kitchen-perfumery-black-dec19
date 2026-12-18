"""Kitchen perfumery: a beginner DIY perfume inspired by Black Opium.

Writes one entry text (<= 1000 characters) to entry.txt inside the
directory named by the MAKEFUN_OUTPUT_DIR environment variable,
falling back to /output when the variable is not set.
"""

import os
from pathlib import Path


ENTRY = (
    "Black Opium-inspired EDP, 100g batch (15% concentrate): top "
    "pear/pink pepper, heart jasmine/orange blossom/coffee, base "
    "vanilla/patchouli/cedar. Weigh (0.01g scale, gloves) into amber "
    "glass: vanilla absolute 4.0g, coffee CO2 extract 3.0g, jasmine "
    "absolute 2.0g, orange blossom absolute 1.5g, patchouli essential "
    "oil 1.5g, cedarwood essential oil 1.5g, pear accord 1.0g, pink "
    "pepper essential oil 0.5g (=15.0g concentrate). Add 85.0g "
    "perfumer's alcohol (190-proof ethanol). Mix base-first: stir "
    "vanilla, patchouli, cedar, coffee until dissolved, then "
    "jasmine/orange blossom, finally pear/pink pepper; add alcohol, "
    "cap, shake 1 min, label/date. Macerate 4 weeks dark/cool, shake "
    "daily week 1 then weekly; rest 48h, filter if cloudy, "
    "bottle/spray. Safety: patch-test inner elbow, wait 24-48h, stop "
    "if red/itchy; obey supplier/IFRA maxima (dilute more if any "
    "exceeds); flammable—keep from flame, eyes, children, broken skin."
)


# Proportion notes (grams, concentrate = 15.0g of a 100.0g batch):
#   vanilla absolute        4.0   coffee CO2 extract      3.0
#   jasmine absolute        2.0   orange blossom absolute 1.5
#   patchouli essential oil 1.5   cedarwood essential oil 1.5
#   pear accord             1.0   pink pepper ess. oil    0.5
# Vanilla and coffee lead, as in the reference; white flowers form
# the heart; pear and pink pepper stay a bright, small top accord.
# Every step is a round 0.5g increment, weighable on a kitchen scale,
# and 15.0g concentrate + 85.0g alcohol gives a standard 15% EDP.


def output_dir() -> Path:
    """Return the directory the entry file should be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


# Safety and curing, in brief: mix base notes first so thick absolutes
# dissolve before the volatile top notes go in, macerate four weeks in
# a dark, cool place (shaking daily in week one, then weekly), rest
# 48 hours before bottling, and always patch-test on the inner elbow
# for 24-48 hours before wearing. Supplier/IFRA maxima for each
# material override this recipe: dilute further if any limit is lower.
# The finished spray is flammable and must stay away from flame, eyes,
# children, and broken skin.
# Parent review: sums rechecked 15.0g concentrate + 85.0g alcohol = 100.0g.


def main() -> None:
    """Write the entry text to entry.txt, creating the folder first."""
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {target_file}")


if __name__ == "__main__":
    main()
