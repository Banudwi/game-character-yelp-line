#!/usr/bin/env python3
"""Write the one-line Yelp-review entry for the make.fun bounty.

Draft shape (139 characters, one line, within the 1-199 gate):
a one-star Yelp rating opens the review, then a counted abandonment
(23 minutes AFK in a boss fight) sets up the human consequence --
the healer writes the character's will and the tank holds the funeral
-- before the sting: the player returns and asks why the party wiped.
The turn is people reacting to the player's habit, not an explanation.
"""

import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ Left me AFK in a boss fight for 23 minutes; our healer wrote "
    "my will, the tank held my funeral, and he came back asking why we wiped."
)


def validate_entry(entry: str) -> None:
    """Enforce the bounty gate: one line, 1-199 characters."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(
            f"ENTRY must be 1-199 characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
