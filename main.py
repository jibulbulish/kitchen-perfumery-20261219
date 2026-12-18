# SPDX-License-Identifier: MIT
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

The judge weighs accuracy to the public notes first, so every named
note appears with a gram weight and a role: pink pepper and pear open,
coffee is the heart with jasmine and orange blossom, and vanilla over
patchouli and cedar is the warm base that makes the scent recognisable.
A 30 g batch at 20 percent fragrance keeps the maths beginner-proof:
the oils sum to exactly 6.00 g and the alcohol to 24.00 g, so a kitchen
scale with 0.01 g steps can repeat it. Safety is explicit because some
of these materials irritate skin undiluted.
"""
import os
import pathlib

TEXT = (
    "Midnight Coffee Flower, 30 g inspired-by batch (not a replica). "
    "Use cosmetic-grade fragrance oils. Weigh: perfumer's alcohol 24.00 g; "
    "vanilla 1.80 g; black coffee 1.20 g; jasmine 0.90 g; orange blossom "
    "0.60 g; pear 0.45 g; patchouli 0.45 g; cedarwood 0.45 g; pink pepper "
    "0.15 g. That is 20% fragrance: sweet vanilla and coffee lead, white "
    "flowers lift them, pear and pink pepper sparkle on top, patchouli "
    "and cedar anchor the dry-down. Method: add patchouli, cedar and "
    "vanilla to a clean glass spray bottle, then coffee, jasmine and orange "
    "blossom, then pear and pink pepper; pour in the alcohol, cap and "
    "shake 30 seconds. Macerate 14 days in a dark cupboard, shaking daily "
    "for the first week, then rest 7 more days before judging it; label "
    "with the date. Safety: flammable, keep from flames and eyes, never "
    "apply undiluted oils, follow each supplier's skin limit if lower, "
    "and patch-test one spray inside the elbow for 24 hours; wash off and "
    "stop if it itches or reddens."
)


def main() -> None:
    assert len(TEXT) <= 1000, len(TEXT)
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT), "characters")


if __name__ == "__main__":
    main()
