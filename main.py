"""Deterministic one-line alarm clock review entry.

Candidates considered:
1. "One star: it wakes me up every morning like it has a personal grudge."
2. "Five stars: screams at 6:30, survives three snoozes, and somehow
   still believes I'll become a person before coffee."
3. "Great alarm. Terrible friend. It tells the truth at 6:30 a.m."

Winner rationale: candidate 2 stacks three escalating beats (the scream,
the snoozes, the misplaced faith) and lands on a relatable pre-coffee
punchline, so it reads as a real review and a joke at once.
"""

import os
from pathlib import Path

ENTRY = (
    "Five stars: screams at 6:30, survives three snoozes, and somehow "
    "still believes I'll become a person before coffee."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
