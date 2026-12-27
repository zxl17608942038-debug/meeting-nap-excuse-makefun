#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting - one-liner for the make.fun bounty.

Waking excuse: power-saving mode until the part that could not be an email.
Final revision: power-saving image kept; verified twice under the limit.
"""
import os
from pathlib import Path

LINE = "Sorry — I wasn't asleep, I was in power-saving mode until this meeting reached the part that couldn't be an email."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
