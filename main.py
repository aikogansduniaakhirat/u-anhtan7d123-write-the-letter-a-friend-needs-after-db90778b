#!/usr/bin/env python3
"""Writes the entry letter to /output/entry.txt.

make.fun program/v1: no network, stdlib only. The gate accepts UTF-8 text of
1..700 characters that is not only whitespace, so the letter is stored here
verbatim and the byte length is asserted before the write.
"""

import os
import pathlib
import sys

LETTER = """Rafi,

I know how it's sitting in you right now. You've opened the app four times since you messaged me, hoping the number moved.

Mine was £340, the money I'd saved for a car. I remember the kitchen light, my tea going cold, and six days where I told nobody.

Here's the only line I'd carve on a wall: the mistake wasn't buying. It was buying where nobody could see me do it. The day I said the number out loud — to Sam, then to you — it shrank into something I could carry.

You're not stupid. You tried a thing. That's a Tuesday, not a verdict.

So tomorrow, tell one person the real number, then start again smaller, with witnesses. I'll be one of them.

— Dana"""


def main() -> int:
    text = LETTER.strip() + "\n"
    size = len(text)
    if not 1 <= size <= 700:
        print(f"entry is {size} characters, gate allows 1..700", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({size} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
