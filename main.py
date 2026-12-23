#!/usr/bin/env python3
"""Aica Image Prompt That Works — make.fun bounty entry.

Writes exactly two lines to /output/entry.txt: a reusable
image-generation prompt that forces one concrete visual detail,
then that detail named plainly. The sealed gate caps the whole
file at 140 characters, so both lines plus their newlines stay
well under it. Deterministic: the same bytes on every run.
Python standard library only.
"""

import os

PROMPT = (
    "35mm photo of [subject] mid-action, eye level, side light, "
    "one chipped blue enamel mug at the frame's edge"
)
DETAIL = "chipped blue enamel mug"
TEXT = PROMPT + "\n" + DETAIL + "\n"
MAX_CHARS = 140
GENERIC_WORDS = (
    "stunning",
    "beautiful",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, "entry must fit the 140-char gate"
    assert len(PROMPT) <= 140, "prompt line must fit 140 characters"
    lines = TEXT.rstrip("\n").split("\n")
    assert len(lines) == 2 and all(line.strip() for line in lines), (
        "exactly two non-blank lines"
    )
    lowered = TEXT.lower()
    assert not any(word in lowered for word in GENERIC_WORDS), (
        "no generic quality words"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
