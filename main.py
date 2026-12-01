#!/usr/bin/env python3
"""Write our one-star review of Planet Earth to /output/entry.txt.

The review (98 characters, one line):

    ★☆☆☆☆ One star. Earth: the Wi-Fi dies the moment I step outside
    — and outside is the whole planet.

Why this line: the star rating plus "One star" plus "Earth:" makes it
unmistakably a 1-star review of the planet; the complaint (phone Wi-Fi
dying the moment you step outside) is concrete and universal, not a
vague grumble about weather or Mondays; and the turn reframes it at
planetary scale — outside IS the whole planet, so Earth is one giant
Wi-Fi dead zone. One clear image, nothing wasted.
"""

import os
import sys

# The review. Written as one literal so the file holds exactly this line.
REVIEW = (
    "★☆☆☆☆ One star. Earth: the Wi-Fi dies the moment I step outside "
    "— and outside is the whole planet."
)

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 159
# characters, and not only white space. Refuse to write anything that
# would fail it, instead of silently producing an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 159

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_gate(text):
    """Return an error message if text would fail the gate, else None."""
    if not text or not text.strip():
        return "review is empty or whitespace-only"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "review is %d characters, outside the %d-%d gate" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if "\n" in text or "\r" in text:
        return "review must be a single line"
    return None


def main():
    error = check_gate(REVIEW)
    if error is not None:
        print("gate check failed: %s" % error, file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Exactly the review, no trailing newline: the file is the line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
