#!/usr/bin/env python3
"""Write the pillow's alibi to the entry file (pure stdlib)."""

import os
from pathlib import Path

LINE = (
    "Six years you've drooled on me without a raise. "
    "I didn't make you late \u2014 I took my back pay in sleep."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    # Gate guard: the brief wants one tight line, 1-160 characters,
    # with no embedded newline sneaking a second line into entry.txt.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
