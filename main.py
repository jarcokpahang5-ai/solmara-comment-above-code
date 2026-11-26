#!/usr/bin/env python3
"""Entry for 'The Comment Above the Code' bounty.

Writes one funny line — the comment a programmer wrote above their code —
to /output/entry.txt and prints exactly that line to stdout.
Pure Python 3 standard library, deterministic, no network.
"""

import os

ENTRY = "# I wrote this at 3 AM. It works. Nobody knows why. Not even me. Please don't touch it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
