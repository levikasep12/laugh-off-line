#!/usr/bin/env python3
"""Entry program for The One-Line Laugh-Off.

One funny line on any topic: houseplants bought as proof of
responsibility, dead of the very neglect they were meant to
disprove. The script keeps the line to a single breath (one
line, at most 200 characters), checks the twist survived any
edit, and writes entry.txt into the output directory without
touching the network, the clock, or the working directory.
"""

import os
from pathlib import Path

LINE = (
    "My plants died of neglect, which is impressive given I bought "
    "them to prove I could keep something alive, and they knew."
)

MAX_CHARS = 200


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the line is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the line spills onto a second line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the line runs to {len(cleaned)} characters")
    if "neglect" not in cleaned:
        raise ValueError("the twist lost its key word")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(LINE) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
