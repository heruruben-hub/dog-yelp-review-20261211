#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry."""

import os
import sys

LINE = (
    "★★★★☆ 4/5 — He vacuums up my carefully buried left sock like it's "
    "trash, yet every night he lifts the blanket so I can steal his "
    "warm spot; terrible housekeeping, excellent human."
)


def main() -> int:
    line = LINE.strip()
    if not (1 <= len(line) <= 199) or "\n" in line or "\r" in line:
        line = "★★★★☆ 4/5 — Would live here again."
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    try:
        parent = os.path.dirname(os.path.abspath(out))
        os.makedirs(parent, exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        try:
            with open("./entry.txt", "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
        except OSError:
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
