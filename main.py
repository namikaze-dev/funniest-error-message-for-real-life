"""Funniest Error Message for Real Life Wins.

One sentence, at most 25 words, with a realistic error code: the
universal Monday problem of motivation gone missing, delivered deadpan
as a system dialog. The joke lands on first read because everyone has
met a Monday that refuses to boot, and the punchline — insert coffee —
sits at the very end so the read earns it. "Failed to load" keeps the
system voice consistent from code to punchline.
"""

import os

ENTRY = "Error 404: Motivation not found — your Monday failed to load, please insert coffee and retry."

MIN_CHARS = 1
MAX_CHARS = 180
MAX_WORDS = 25


def write_entry():
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"ENTRY is {len(ENTRY)} characters; gate requires "
            f"{MIN_CHARS}-{MAX_CHARS} characters."
        )
    if len(ENTRY.split()) > MAX_WORDS:
        raise ValueError(
            f"ENTRY is {len(ENTRY.split())} words; gate requires "
            f"at most {MAX_WORDS} words."
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
