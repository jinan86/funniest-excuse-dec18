#!/usr/bin/env python3
"""Write one excuse for a forgotten meeting to entry.txt.

The employee rehearsed so well in the shower that the brain filed the
meeting under "done" -- an honest confession a boss can actually laugh
at, in a single sentence.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I rehearsed my update in the shower so well "
    "that my brain marked the meeting attended."
)


def validate(line: str) -> None:
    """Assert the gate: 1-150 UTF-8 characters, not only whitespace,
    one sentence of at most 20 words on a single line."""
    assert 1 <= len(line) <= 150, "line must be 1-150 characters"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be a single line"
    assert len(line.split()) <= 20, "line must be at most 20 words"
    assert line.endswith("."), "line must end as one sentence"
    assert line.count(".") == 1, "line must be a single sentence"
    line.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
