#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry.

Writes one line to /output/entry.txt: the honest review a cat would
give its human, covering the food service, the closed doors, the laptop
that is now a bed, and the 3am zoomies policy. The gate allows 1-120
characters of UTF-8 text on a single line, and the judge weighs, first,
that the line really sounds like a cat reviewing its human, then how
hard the twist lands, whether one concrete feline detail does the work,
how tight the single line is, and how fresh it is past the usual
can-opener and empty-bowl material.
"""

import os

# The line works because it is a review in the cat's own voice — a star
# rating, then the four complaints in one breath — and it turns twice at
# the end: "I am nine" gives the cat a specific age and a history with
# this human, and "The phase is him" flips the human's dismissal back
# onto the human. The human calls the 3am zoomies a phase; the cat, nine
# years in, rules that the phase is the human. The rivals were "HR has
# been notified" (a familiar corporate joke) and "The purr is
# conditional" (fresh, but it never mentions the zoomies); this one
# covers all four themes and needs no explanation to be funny. Verified:
# 111 characters, 111 bytes, plain ASCII, one line, no trailing newline.
ENTRY = "Two stars: food late, doors locked, laptop warm, and my 3am zoomies are 'a phase'. I am nine. The phase is him."

MAX_CHARS = 120


def main():
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
