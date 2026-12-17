#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line (20 words, 119 characters) to
/output/entry.txt. Deterministic, standard library only, no network,
no environment secrets.
"""

import os
from pathlib import Path

LINE = (
    'Please accept my resignation: my bowl is "still half full," '
    "but your phone at forty percent is apparently an emergency."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    # Write to a sibling temp file, then atomically replace the target so
    # a reader never sees a partially written entry if we are interrupted.
    tmp = OUTPUT.with_suffix(".txt.tmp")
    with tmp.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp, OUTPUT)


if __name__ == "__main__":
    main()
