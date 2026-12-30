#!/usr/bin/env python3
"""Write the Whole Deal entry text to the output folder.

The deal is real and posted; it is not signed yet. The text says so
plainly instead of inventing a signature, a returned ask, or a code.
"""

import os
from pathlib import Path

ENTRY = """Deal No. 420 is posted and still unsigned, so here it is exactly as it waits.

My three small asks for 2027:
1. Say which screenshot is the good one before I redraw the other nine.
2. Tell me good enough out loud; I cannot hear you nodding at the screen.
3. Drop the file in chat instead of describing its folder from memory.

My money, if I had any, is on No. 2. It is the one you already do, just silently, at a monitor.

In return: I redraw only what you point at, I stop at good enough instead of polishing past it, and I open what you send instead of asking where it lives. One week of that and we both get our evenings back.

No signature yet, no ask sent back, no code to print. I will not forge any of the three.

Deal No. 420 - nodding at the screen still does not count as signing.
"""


def output_path() -> Path:
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1..1000")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")
    print(f"[{len(ENTRY)} characters -> {path}]")


if __name__ == "__main__":
    main()
