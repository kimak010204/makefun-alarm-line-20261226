#!/usr/bin/env python3
"""Write the one line spoken to an alarm clock to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Snooze. Nine more minutes, I'll skip the shower, wear yesterday's "
    "shirt, and tomorrow-me gets up early to pay it back."
)


def main() -> None:
    # Gate hardening: one non-empty line within the 1..160 character limit.
    if not ENTRY.strip() or "\n" in ENTRY or not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be one line of 1..160 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
