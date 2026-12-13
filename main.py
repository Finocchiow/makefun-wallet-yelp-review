#!/usr/bin/env python3
"""Entry for: Your Wallet's One-Line Yelp Review of Your Spending.

Writes the wallet's one-star review of its owner to entry.txt.
The wallet kept the emergency twenty through three jobs and two
breakups, then got replaced by a loyalty card for a shop that
already closed. Loyalty measured in years, traded for points
that can never be spent: that is the whole review, and the
emergency twenty is still in there, unspent and unthanked.
"""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Three jobs, two breakups, one emergency $20 I guarded "
    "for years, and he replaced me with a loyalty card for a shop "
    "that closed in 2023."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 199, f"gate is 1-199 characters, got {len(LINE)}"
    assert LINE.startswith("★☆☆☆☆"), "review must open with its star rating"
    assert "$20" in LINE and "2023" in LINE, "specifics carry the joke"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"entry.txt written ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
