#!/usr/bin/env python3
"""Texts From Your Future Self.

A one-liner bounty entry: prints exactly one original funny line,
a text from your future self. Deterministic: same output every run.
"""

LINE = (
    "Future you here: stop buying storage bins — "
    "it's 2036 and I'm still tripping over the ones you bought in 2026."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
