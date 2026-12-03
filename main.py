#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-star-style review sentence about adulthood to
/output/entry.txt and self-checks it against the competition rules:
one line, 1-160 characters, at most 25 words, non-empty.
"""

import os

ENTRY = (
    "One star: I can finally eat ice cream for dinner, but I spent "
    "the money on a plumber and ate standing up."
)


def main() -> None:
    # The review: the freedom adulthood promises, priced by a plumber.
    text = ENTRY.strip()

    # Self-checks against the competition rules.
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be <= 25 words, got {len(text.split())}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)

    print(f"Wrote /output/entry.txt ({len(text)} chars, {len(text.split())} words)")


if __name__ == "__main__":
    main()
