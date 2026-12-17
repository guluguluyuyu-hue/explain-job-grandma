#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes a single sentence (at most 25 words) explaining a modern job
so a grandma both understands it and laughs, to /output/entry.txt.
"""

import os
import re

ENTRY = (
    "I'm a social media manager: I photograph a restaurant's lunch, "
    "post it online, and beg strangers to argue underneath."
)


def validate(text: str) -> None:
    """Assert the brief's hard limits: <=200 chars, <=25 words, one sentence."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    words = text.split()
    assert len(words) <= 25, f"entry must be at most 25 words, got {len(words)}"
    terminators = re.findall(r"[.!?]+(?=\s|$)", text)
    assert len(terminators) == 1 and text.endswith((".", "!", "?")), (
        "entry must be exactly one sentence"
    )


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)

    # Read back as UTF-8 and confirm the gate on what was actually written.
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == text
    validate(written)
    print(written)
    print(f"({len(written)} chars, {len(written.split())} words, one sentence)")


if __name__ == "__main__":
    main()
