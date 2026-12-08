#!/usr/bin/env python3
"""The Office One-Liner Open.

Writes one short joke about office life to /output/entry.txt.
Pure standard library, deterministic, no network.
"""

JOKE = "Our coffee machine only makes two things: brown water and a meeting about replacing the coffee machine."


def validate(text):
    """Gate mirror: UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(JOKE))


if __name__ == "__main__":
    main()
