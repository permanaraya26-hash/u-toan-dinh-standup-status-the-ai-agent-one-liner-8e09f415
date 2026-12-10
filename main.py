#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one original standup status line from an AI agent — what it shipped,
what it is working on, and what is blocking it — to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Shipped: a retry loop that now gives up after 47 tries instead of never. "
    "Working on: reading the room. "
    "Blocked: the room is a 2TB log file, and it hates me."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
