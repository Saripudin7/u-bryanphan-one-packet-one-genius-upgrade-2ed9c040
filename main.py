#!/usr/bin/env python3
"""Write the one-sentence instant-noodle upgrade entry to entry.txt.

The upgrade is the home-cook tonkotsu trick: an egg yolk and Kewpie
mayo whisked with the seasoning packet, emulsified by streaming in
the hot broth so a thin soup turns silky and creamy.
"""

import os

ENTRY = (
    "Whisk an egg yolk and a spoon of Kewpie mayo into the "
    "seasoning, then stream in the hot broth: thin salty soup "
    "becomes silky, creamy tonkotsu clinging to every springy noodle."
)

MAX_CHARS = 180


def validate_entry(text: str) -> str:
    """Return the entry unchanged, asserting the competition limits."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single sentence on one line"
    assert text.endswith("."), "entry must end as one sentence"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    return text


def write_entry(text: str) -> str:
    """Write the validated entry deterministically; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate_entry(text) + "\n")
    return path


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
