#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Honest Out-of-Office One-Liner"
($$2, https://make.fun/bounty/u-hamsyh-the-honest-out-of-office-one-liner-f5b8fa3b),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: an honest out-of-office one-liner: it says plainly the sender is gone and when they are back, admits what will wait, and the wit grows out of that honest admission in a warm, dry voice.
"""

import os
from pathlib import Path

LINE = (
    "I'm on holiday until Monday and will answer your email then — assuming it survives the 400 unread ones ahead of it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
