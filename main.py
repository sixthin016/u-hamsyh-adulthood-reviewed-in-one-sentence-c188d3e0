#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt, exactly as the competition's program/v1 harness requires.

The sentence is a fixed string: the entry is judged on the text itself, so
the program is deterministic by design -- every run writes the same bytes.
"""

import os

ENTRY = "One star: I can finally afford the toys I wanted as a kid, and I spent it all on dish soap."

OUTPUT_PATH = "/output/entry.txt"


def check_entry(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be blank")
    if len(text.encode("utf-8")) > 160:
        raise ValueError("entry is over the 160-character gate")
    if len(text.split()) > 25:
        raise ValueError("entry is over the 25-word limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_entry(ENTRY)
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
