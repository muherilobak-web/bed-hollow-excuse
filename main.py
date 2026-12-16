#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I memorized your spine, warmed your feet, and deepened the hollow "
    "under your hips \u2014 now climb out of your own shape."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
