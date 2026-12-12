#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the single-line entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), UTF-8, with no trailing newline.
"""

import os
import sys
from pathlib import Path

ENTRY = "Restart required. Choose [Now], [In 10 minutes], or [During your 9:04 screen-share with 41 clients watching]."

MAX_CHARS = 199


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newline characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS}-character limit"
        )
    # The popup must name the restart it is forcing; a line that only
    # jokes about updates without the restart demand is off-brief.
    if "restart" not in text.lower():
        raise ValueError("entry must be a restart-required popup line")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing whitespace")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="")
    print(f"wrote {len(ENTRY)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
