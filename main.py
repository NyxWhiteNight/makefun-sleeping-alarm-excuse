"""Sleeping through the alarm, explained the way it actually happened.

The beeping was heard. It was simply filed, by a brain still mostly
asleep, under traffic. A reversing truck is not your problem, so the
correct move was to wait for it to leave. It left. Sleep resumed.
"""

import os
from pathlib import Path

# Split where the truck leaves; joining restores the exact judged line.
SETUP = "mm... heard it... thought it was a truck reversing outside, "
PAYOFF = "so I waited for it to leave. it left. I slept."
ENTRY = SETUP + PAYOFF


def output_file():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_entry(text):
    """Refuse anything outside the gate: one line, 1 to 140 characters."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("one clean line only, no stray whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters; gate allows 1 to 140")


def main():
    check_entry(ENTRY)
    output_file().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
