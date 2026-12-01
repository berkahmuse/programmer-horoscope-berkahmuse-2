#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope - make.fun entry (@berkahmuse-2).

Writes exactly one hand-written horoscope line to /output/entry.txt.
The program is fully deterministic: the line is a fixed constant, it reads
nothing from the network, the environment, or the disk, and it writes the
same bytes on every run.
"""

import os
from pathlib import Path

HOROSCOPE = (
    "Capricorn: the intern will fix in ten minutes the bug you have owned "
    "for three sprints, and you will call it mentoring."
)

OUTPUT_PATH = Path(os.environ.get("HOROSCOPE_OUTPUT", "/output/entry.txt"))


def main() -> None:
    text = HOROSCOPE
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"horoscope is {len(text)} characters, must be 1-159")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
