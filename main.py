#!/usr/bin/env python3
"""Deterministic entrypoint for The Office One-Liner Open.

Writes the one-line office joke to /output/entry.txt.
Pure standard library, no input, no randomness: every run
produces byte-identical output.
"""

import os

ENTRY = "My calendar has three meetings: the 15-minute one that takes an hour, the hour one that takes a morning, and the 'quick sync' that ate my entire Tuesday."
# Deterministic by construction: ENTRY is a fixed literal, so every run writes identical bytes.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
