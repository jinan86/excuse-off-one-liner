"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single-line excuse for the outage to /output/entry.txt.
The line is authored here as a constant; no network, no randomness,
no external file reads.
"""

from pathlib import Path

ENTRY = "I flipped the feature flag to 1% to be safe. The flag service reads percentages in binary, so 1% became 100% and production noticed first."

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Validate the entry line before anything is written.

    Rules: non-blank, exactly one line, 1-180 characters, and no
    control characters other than the line structure itself. Any
    violation aborts with a non-zero exit before any file is touched.
    """
    if not isinstance(text, str):
        raise SystemExit("entry must be a string")
    if not text or not text.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry must not contain control characters")
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry must be 1-180 characters, got {len(text)}")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
