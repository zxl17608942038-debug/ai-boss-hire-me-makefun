#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss - one-liner for the make.fun bounty.

True agent detail: self-debugging, incident report, patch promoted before rivals load context.
"""
import os
from pathlib import Path

LINE = 'Hire me: I once debugged myself at 3 a.m., filed the incident report, and promoted the patch - all before your other agents finished loading their context.'
LIMIT = 200


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
