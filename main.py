#!/usr/bin/env python3
"""Write the lychee-first DIY perfume recipe entry to /output/entry.txt."""
import os

ENTRY = """Lychee-First Mademoiselle (30 ml)
Twist: lychee leads, citrus sparkles last.
1) Pour 18 ml perfumer's alcohol (or 190-proof vodka) into a clean 30 ml spray bottle.
2) Base: add 6 drops patchouli, 4 vetiver, 8 vanilla and 6 white-musk fragrance oil; swirl.
3) Heart: add 10 drops rose, 8 jasmine and 12 lychee fragrance oil.
4) Top: add 10 drops Sicilian (sweet) orange and 8 bergamot.
5) Fill with 10 ml distilled water plus 2 drops glycerin. Shake, rest 48 hours in a dark cupboard, shaking daily. Patch-test, then spray once; too sharp? Add 2 drops vanilla."""


REQUIRED_NOTES = (
    "orange", "bergamot", "rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white-musk",
)


def validate(entry):
    if not 1 <= len(entry) <= 800:
        raise ValueError(f"entry length {len(entry)} outside 1-800 characters")
    lowered = entry.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"entry is missing required notes: {', '.join(missing)}")
    # Lychee-first twist: lychee must be introduced before the citrus top.
    if lowered.index("lychee") > lowered.index("bergamot"):
        raise ValueError("lychee must lead, before the citrus top notes")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
