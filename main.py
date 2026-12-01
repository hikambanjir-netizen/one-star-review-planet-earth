#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — writes the chosen review to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

REVIEW = (
    "One star. 71% of the floor plan is water you can't drink, "
    "and the other 29% is mostly stairs — would not recommend this planet."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= 159:
        raise ValueError("review must be 1-159 characters for the gate")
    if not REVIEW.strip() or "\n" in REVIEW:
        raise ValueError("review must be a single non-blank line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
