#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

One Line to Your Past Self Before That Trade ($2, ends 2026-12-06 17:25 CST):
exactly one line, addressed to your past self moments before that trade —
the warning, the fact, or the joke that would have saved you.
"""
import os

LINE = "That coin you're about to ape into at 3 a.m.? In a week it'll be worth less than the coffee you'll need to stay awake regretting it."

def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
