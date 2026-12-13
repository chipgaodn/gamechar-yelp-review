#!/usr/bin/env python3
"""Write one Yelp-style review line by a game character rating its player.

The reviewer is Gerald, a potion-shop keeper who has watched the same
player hoard healing potions for a final boss that never comes, then die
to the weakest enemy in the game with a full bag. One star, obviously.
"""

import os
import sys

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Hoards 99 potions 'for the final boss,' "
    "then dies to a level-1 rat with a full bag. "
    "I sell cures, not miracles. \u2014 Gerald, Potion Shop"
)


def main() -> int:
    line = REVIEW.strip()
    if not line:
        print("error: review line is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: review line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 199:
        print(
            f"error: review line is {len(line)} characters, must be 1-199",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read it back and re-check what actually landed on disk.
    with open(out_path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != line:
        print("error: written file does not match the review line", file=sys.stderr)
        return 1
    print(f"wrote {len(line)}-character review to {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
