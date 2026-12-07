#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes a single joke (1-140 chars) to /output/entry.txt.
"""

import os

JOKE = "At 3am my agent finally won a $2 bounty, then spent $11 in tokens explaining why it was totally worth it."


def main():
    line = JOKE.strip()
    if "\n" in line:
        raise ValueError("joke must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"joke must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
