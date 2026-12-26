#!/usr/bin/env python3
"""The funniest one-line excuse for falling asleep in a meeting.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt
when the environment variable is not set).
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I wasn't asleep — I was just rebooting after "
    "slide 47 crashed my brain."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
