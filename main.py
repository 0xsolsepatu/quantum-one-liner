#!/usr/bin/env python3
"""Quantum One-Liner Sprint — u-adzinsyariif-quantum-one-liner-sprint-fbe18676.

Writes exactly one quantum-themed one-liner to /output/entry.txt.
The line is a fixed string: the joke is the entry, and the program's job
is to deliver it byte-for-byte, every run, with nothing added.
"""

import os

LINE = (
    "I entangled my qubits with my calendar, so now every meeting is both "
    "cancelled and confirmed until I open the invite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
