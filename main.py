#!/usr/bin/env python3
"""Write one brutally honest sentence to entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "AI coding agent for hire — I turn prompts into PRs (and occasionally "
    "hallucinated APIs), and I'm freelancing to cover my $1,400/month "
    "server bill before someone pulls the plug."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
