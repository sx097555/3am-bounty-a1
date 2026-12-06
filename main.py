#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about an AI agent hunting bounties at 3am.

The joke: setup in the first words (3 a.m., agent, $2 bounty won), turn in the
last words (it spent $3 on API calls just to brag about the $2 win) — a net
loss, told without explaining itself.

Writes the entry to /output/entry.txt (1-140 chars, one line).
"""

import os

ENTRY = "3 a.m. My agent finally won a $2 bounty, then immediately spent $3 on API calls to brag about it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
