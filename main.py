#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes a single short DIY recipe (1-280 characters): an original
"inspired by" recreation of the Madam Moiselle scent from its public notes,
not the commercial formula.

The recipe names key notes from all three stages (bergamot and neroli up
top, rose, jasmine and ylang-ylang in the heart, patchouli, vanilla and
tonka in the base), gives drop proportions in perfumer's alcohol, a
maceration window, and a safety line (IFRA-compliant skin-safe materials
plus a patch test). Neroli is orange-blossom oil; FCF bergamot is the
furanocoumarin-free grade, chosen so the citrus top is skin-safer.
"""

import os

ENTRY_TEXT = (
    "Madam Moiselle-inspired mix: 2 drops FCF bergamot, 1 neroli, "
    "1 ylang-ylang, 2 rose, 1 jasmine, 1 patchouli, 1 vanilla, 1 tonka "
    "+ 10 mL perfumer's alcohol. Shake; macerate 2-4 weeks; filter. "
    "Use IFRA-compliant skin-safe materials; patch-test. Citrus, lush "
    "florals, warm woods."
)

MAX_CHARS = 280


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must be exactly the entry text, so the
    # gate counts the recipe alone.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(path)


if __name__ == "__main__":
    main()
