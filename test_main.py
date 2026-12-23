#!/usr/bin/env python3
"""Format checks for the phone-at-1% excuse entry."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from main import LINE


def test_line_format() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, limit is 140"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert "1%" in LINE, "entry must be about dying at 1% battery"
    assert "I'll" in LINE and " me " in LINE, "entry must be in the phone's voice"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "no quotation marks around the whole line"
    )
    assert LINE.endswith("."), "entry must be one complete sentence"


def test_program_writes_entry() -> None:
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, str(here / "main.py")],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert written == LINE + "\n"
    assert result.stdout.strip() == LINE


if __name__ == "__main__":
    test_line_format()
    test_program_writes_entry()
    print(f"OK: one line, {len(LINE)} characters (limit 140), entry.txt written")
