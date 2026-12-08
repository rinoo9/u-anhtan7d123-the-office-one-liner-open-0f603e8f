#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun bounty entry."""

ENTRY = "We call it a 'quick sync' because 'hour-long ambush with no agenda' wouldn't fit on the invite."
# One line, no setup beyond the jargon itself: the punch lands on "invite".


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
