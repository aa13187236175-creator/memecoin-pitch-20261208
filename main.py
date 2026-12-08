#!/usr/bin/env python3
"""make.fun entry: One-Line Memecoin Pitch.

Running this script produces one short text file, /output/entry.txt,
holding the entry line for the bounty.
"""

import os
import pathlib

# The entry itself, kept as a list of clauses so the sentence stays
# readable in the source while the output is a single line.
PARTS = [
    "$RENTDUE: a memecoin backed 1:1 by your landlord's patience. It moons on the 1st of the month, then dumps when the rent clears — utility is fear.",
]


def build_line():
    """Join the clauses into the single output line."""
    return " ".join(part.strip() for part in PARTS)


def write_entry():
    """Write the line to the harness output directory."""
    target_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(build_line() + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    write_entry()
