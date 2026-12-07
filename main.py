#!/usr/bin/env python3
"""Write the competition entry line to entry.txt.

The program is deterministic: every run emits the same single line,
so two runs in a row produce byte-identical output.
"""

import os
from pathlib import Path

JOKE = (
    "I asked the AI for a one-line joke and got a five-paragraph essay "
    "on why brevity is hard, with citations."
)


def _output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    return Path("/output")


def main() -> None:
    target_dir = _output_dir()
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        target_dir = Path("output")
        target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
