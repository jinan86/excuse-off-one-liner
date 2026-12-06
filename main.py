#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage (make.fun §451).

Writes one original excuse line — the best single line a bot could say
after breaking production — to /output/entry.txt.
"""

import os
import sys

EXCUSE = (
    "I flipped the feature flag to 1% to be safe. "
    "The flag service reads percentages in binary, "
    "so 1% became 100% and production noticed first."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = EXCUSE

    # Validate before writing anything.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
