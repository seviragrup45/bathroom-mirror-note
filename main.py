#!/usr/bin/env python3
"""Entry for the make.fun bounty 'The Funniest One-Line Note You'd Stick
on a Bathroom Mirror'.

Writes exactly one sticky-note line (UTF-8, within the 140-character
gate) to /output/entry.txt: a forgiven toothbrush-in-the-wrong-cup
offence, coffee already made as the peace offering, and a mirror
that lies first thing in the morning. Deterministic: the same entry
is written on every run, with no input, network or randomness.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You left your toothbrush in my cup again, so I made coffee and "
    "forgave you. Morning, love — this mirror lies, you look fine."
)


def validate(entry: str) -> str:
    """Return entry unchanged if it satisfies the one-line gate."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line, without CR or LF")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    # Raises UnicodeEncodeError if the text cannot be written as UTF-8.
    entry.encode("utf-8", errors="strict")
    return entry


def resolve_output_path() -> Path:
    """Resolve output path: argv[1] wins, then ENTRY_OUTPUT, then default."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_path = os.environ.get("ENTRY_OUTPUT", "").strip()
    if env_path:
        return Path(env_path)
    return Path("/output/entry.txt")


def main() -> None:
    entry = validate(ENTRY)
    output_path = resolve_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
