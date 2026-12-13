#!/usr/bin/env python3
"""Write the one-line trade confession to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Undo May 5, 2022: I swapped 3.8 ETH—$10,600, two semesters' tuition—"
    "for LUNA at $78 because a pinned Discord post called UST 'a savings "
    "account with yield'; by May 12 it wouldn't cover a jeepney fare, so "
    "I repeated a semester on call-center nights. Only my debt stayed pegged."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
