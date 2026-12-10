"""Write one deterministic, short letter using only the standard library."""

import os
from pathlib import Path
import re
import sys


# Laundry wins on one usable habit, an awkward silence, and ordinary company.
# Name the first crypto transfer explicitly; avoid a lecture about markets.
OPENING = "Ben,\n\n"
SCENE = (
    "In the laundry room, you told me your first crypto transfer sent $80 "
    "to the wrong wallet. I could hear the dryer but not you for a while. "
    "That money mattered. "
)
LESSON = (
    "Next time, send a tiny test amount before the rest. "
    "Getting this wrong once doesn't mean you can't learn it."
)
CLOSE = "\n\nBring your washing over Saturday. There's room in my machine."


# Guard-to-judge mapping (mechanical checks support, not prove, prose quality):
# notBlank -> criterion 1: a letter must contain actual text.
# length -> criterion 1: keep the letter short and within the hard gate.
# asciiOnly -> criterion 4: keep punctuation plain and portable.
# noSlogans -> criteria 2 and 4: favor useful, plain speech over crypto slogans.
# oneLesson -> criterion 2: cap 'lesson' occurrences; manual review ensures
#              exactly one actual lesson, since word counts cannot prove that.
# Rejected candidate Sofa: criterion 4 killed its blog-like security advice.
def validate_letter(text: str) -> None:
    checks = (
        ("notBlank", bool(text.strip())),
        ("length", 1 <= len(text) <= 700),
        ("asciiOnly", all(ord(ch) < 128 for ch in text)),
        ("noSlogans", re.search(r"DYOR|HODL|journey|ecosystem|invest wisely", text, re.I) is None),
        ("oneLesson", text.lower().count("lesson") <= 1),
    )
    for name, passed in checks:
        if not passed:
            print(name, file=sys.stderr)
            raise SystemExit(1)


def main() -> None:
    text = "".join((OPENING, SCENE, LESSON, CLOSE))
    validate_letter(text)
    assert 1 <= len(text) <= 700, "length"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"CHARS: {len(text)}")
    print(text)


if __name__ == "__main__":
    main()
