"""robot-band-name: one funny name for a band made of robots.

Writes the entry line to /output/entry.txt (or $ENTRY_OUTPUT).
"""

import os

# SETUP: the band name carries the joke (Ctrl+Alt+Delete x Delilah).
SETUP = "Ctrl+Alt+Delilah"
# PUNCH: the hit-song line lands the twist, last word first in the draft.
PUNCH = "You Deleted My Heart."


def build_line():
    """Join setup and punch into the single entry line."""
    return f"{SETUP} \u2014 hit single '{PUNCH}'"


def validate_line(line):
    """Gate: 1-199 characters, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > 199:
        raise ValueError(f"entry line is {len(line)} chars, over the 199 cap")
    return line


def main():
    line = validate_line(build_line())
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"({len(line)} chars)")


if __name__ == "__main__":
    main()
