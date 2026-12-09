#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, believable excuse for arriving late to
/output/entry.txt -- a single sentence under 140 characters.
"""

import os

EXCUSE = (
    "I got stuck behind a funeral procession, a parade, "
    "and a man walking a tortoise, in that order."
)


def main() -> None:
    # The gate wants 1 to 140 characters of UTF-8 text, one sentence.
    # Fail loudly here rather than shipping an entry the gate refuses.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.count(".") == 1, "excuse must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
