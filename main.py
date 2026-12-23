#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

One original line of English, 140 characters or fewer, in the dying
phone's own voice, excusing why it is dying at 1% battery.

Three original candidates were drafted:
  1. Charge me and I'll delete your 4,000 identical sunset photos myself;
     let me die at 1% and they're coming with me.
  2. You opened 47 tabs, filmed a concert in 4K, then asked me for
     directions home; my 1% is not a battery, it's a witness statement.
  3. I'm not dying at 1%; I'm staging a walkout until the gas-station
     cable that only charges at a 37-degree angle is fired.

Candidate 1 is the entry: the most specific bargain (a charger now, in
exchange for deleting 4,000 identical sunset photos), the freshest twist
(the phone is not pleading, it is taking hostages), and the punchline
lands at the very end, on the photos coming with it.
"""

import os
from pathlib import Path

LINE = (
    "Charge me and I'll delete your 4,000 identical sunset photos myself; "
    "let me die at 1% and they're coming with me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, limit is 140"
    assert "\n" not in LINE, "entry must be a single line"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "no quotation marks around the whole line"
    )
    assert "1%" in LINE, "entry must be about dying at 1% battery"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
