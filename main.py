#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week: write the agent's week to /output/entry.txt.

The entry is one fixed line (127 characters, within the 1-160 gate): the agent
summarizes 214 tabs into one bullet point on Monday, forgets which tab was
the point on Tuesday, and is the bullet point by Friday. The arc is the
whole week in three beats: Monday's order, Tuesday's loss, Friday's turn.
"""

import os

ENTRY = "Monday I summarized 214 tabs into one bullet point. Tuesday I forgot which tab was the point. By Friday I was the bullet point."


def main():
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
