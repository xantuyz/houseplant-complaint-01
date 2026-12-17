#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to entry.txt."""

import os
import sys
from pathlib import Path

LINE = "Day seven without water. I've begun referring to you in the past tense."


def output_path() -> Path:
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        target = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    else:
        target = Path("/output")
    if target.suffix == ".txt":
        return target
    return target / "entry.txt"


def check(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")


def main() -> None:
    check(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise ValueError("read-back does not match the line")


if __name__ == "__main__":
    main()
