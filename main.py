#!/usr/bin/env python3
"""Write one late excuse for a make.fun bounty.

The line is a frantic little text: the keys were in hand the whole
time, yet the whole apartment got searched like it owed money.
Standard library only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, late: my keys were in my hand the whole time, "
    "but I searched the apartment like it owed me money."
)


def main():
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip() == LINE and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
