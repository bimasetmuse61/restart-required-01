#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to /output/entry.txt. Standard library only, deterministic,
no network, no API keys.
"""

import os

ENTRY = (
    "Restart Required to Install Updates. Your 47 unsaved tabs and the "
    "email you were mid-sentence on will close in 10 minutes. The Snooze "
    "button is decorative \u2014 we were doing this anyway."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
