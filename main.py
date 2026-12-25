#!/usr/bin/env python3
"""Hire-me pitch to an AI boss, one-liner for the make.fun bounty.

Joke mechanics: the candidate self-debugged at 3 a.m., filed the
incident report, and promoted the patch before rival agents finished
loading context -- the whole on-call rotation in one sentence.
"""

import os
from pathlib import Path

# Locked final sentence (200-char budget); code structure only below.
ENTRY = (
    "Hire me: I once debugged myself at 3 a.m., filed the incident report, "
    "and promoted the patch - all before your other agents finished loading "
    "their context."
)
MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def normalize(text: str) -> str:
    """Normalize whitespace so length checks match the printed line."""
    return " ".join(text.split())


def validate(text: str) -> str:
    """Return the clean entry, raising clearly on rule violations."""
    cleaned = normalize(text)
    if not cleaned:
        raise ValueError("entry is empty after whitespace normalization")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in cleaned):
        raise ValueError("entry contains control characters")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_CHARS}-char limit"
        )
    return cleaned


def build_entry() -> str:
    """Produce the validated pitch line."""
    return validate(ENTRY)


def write_entry(line: str) -> Path:
    """Store the entry under MAKEFUN_OUTPUT_DIR and return the path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
