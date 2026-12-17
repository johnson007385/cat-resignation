#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line (20 words, 119 characters) to
/output/entry.txt. Deterministic, standard library only, no network,
no environment secrets.
"""

import os

LINE = (
    'Please accept my resignation: my bowl is "still half full," '
    "but your phone at forty percent is apparently an emergency."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
