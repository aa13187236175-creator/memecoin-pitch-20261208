#!/usr/bin/env python3
"""One-Line Memecoin Pitch \u2014 make.fun entry.

Writes a single line to /output/entry.txt.
"""

import os

LINE = ('$NAPTIME: the coin that rugged itself by falling asleep mid-pump. Holders earn yield in dreams and wake up to a whitepaper written in crayon.')


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
