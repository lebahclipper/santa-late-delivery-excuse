#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — one-line entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Ho ho—sorry I'm late. Your kid left milk, cookies, and a 47-slide "
    "deck on why her bike should be bigger. I read it. She's right."
)


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-140 chars, a single line."""
    line = line.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    return line


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
