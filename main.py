#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price call for tomorrow and the single catalyst that gets it there.
Pure Python 3.13 standard library; deterministic.
"""

import os

LINE = (
    "BTC closes tomorrow at $97,385: $612M of Friday spot ETF buying "
    "hits thin Saturday books and forces the $96,000 short stack "
    "to cover."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-160")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "$" not in line:
        raise ValueError("line must name an exact BTC/USD price level")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
