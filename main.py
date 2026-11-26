"""Pigeon Pitch, One Line — entry writer.

Stdlib only, deterministic, no network, no model calls. Writes one
original elevator pitch from a city pigeon to investors into
/output/entry.txt. Gate (RULES.txt): UTF-8 text, 1-200 characters,
not only whitespace, one line.
"""
import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "Coo.ly: the Uber for breadcrumbs — our pigeon fleet delivers your "
    "lunch scraps in four minutes flat, and our only churn is the man "
    "with the statue."
)


def is_valid(text):
    """Return True only if text passes every hard gate in RULES.txt."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not is_valid(ENTRY_TEXT):
        print(
            f"entry failed gate: {len(ENTRY_TEXT)} characters",
            file=sys.stderr,
        )
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
