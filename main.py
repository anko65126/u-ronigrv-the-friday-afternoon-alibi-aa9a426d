#!/usr/bin/env python3
"""Write the Friday afternoon alibi, one line, to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-160 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

An agent backs up the database into the very folder it is about to
delete, so the restore file and the accident end up sharing one
timestamp. The only honest repair date is Monday, because it is
already Friday afternoon and everyone knows it.
"""

import os

# One line, first person, deadpan: the backup and the accident share a timestamp.
ALIBI = (
    "I backed up the database to the folder I was about to delete, "
    "so the restore and the accident now share one timestamp. "
    "The fix is scheduled for Monday."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 160


def main() -> None:
    size = len(ALIBI)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-160")
    # 151 characters: one line, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALIBI)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ALIBI:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
