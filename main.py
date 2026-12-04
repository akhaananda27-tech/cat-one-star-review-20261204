#!/usr/bin/env python3
"""Print the cat's one-star review of its owner's home office."""
import os
from pathlib import Path

# SPDX-License-Identifier: MIT

REVIEW_FILE = "review.txt"


def main() -> None:
    review_path = Path(__file__).resolve().parent / REVIEW_FILE
    text = review_path.read_text(encoding="utf-8").strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        (Path(out_dir) / "output.txt").write_text(text + "\n", encoding="utf-8")
    print(text, flush=True)


if __name__ == "__main__":
    main()
