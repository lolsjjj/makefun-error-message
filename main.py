#!/usr/bin/env python3
"""Funniest error message for real life: validate the one-line entry, then
write it to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. Reads entry.txt next to this script, checks it
against every published rule of the bounty -- 1 to 180 characters, exactly
one sentence, at most 25 words, a realistic error code, no control
characters -- and writes it with a single trailing newline. Nothing is
written when a check fails: a bad entry is refused loudly here instead of
reaching the gate as an invalid submission.
"""

import os
import re
import sys
from pathlib import Path

MAX_CHARS = 180
MAX_WORDS = 25
# A realistic error code: a named code such as ERR_DRYER_404, or a bare
# numeric code such as 404.
ERROR_CODE = re.compile(r"\b(?:ERR_[A-Z0-9_]+|\d{3,})\b")


def fail(reason: str) -> "NoReturn":
    sys.stderr.write(f"entry.txt rejected: {reason}\n")
    raise SystemExit(1)


def validate(text: str) -> str:
    """Return the entry with its trailing newline normalised, or exit 1."""
    stripped = text.rstrip("\n")
    if not stripped.strip():
        fail("entry is empty or only whitespace")
    if len(stripped) > MAX_CHARS:
        fail(f"entry is {len(stripped)} characters, over the {MAX_CHARS} limit")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in stripped):
        fail("entry contains a control character")
    words = stripped.split()
    if len(words) > MAX_WORDS:
        fail(f"entry has {len(words)} words, over the {MAX_WORDS}-word limit")
    # Exactly one sentence: a single period, and it must be the last
    # character; no other sentence terminators anywhere.
    if not stripped.endswith("."):
        fail("entry does not end with a full stop, so it is not one sentence")
    if stripped.count(".") != 1:
        fail(f"entry has {stripped.count('.')} full stops, expected exactly 1")
    if re.search(r"[!?]", stripped):
        fail("entry contains '!' or '?', so it is not exactly one sentence")
    if not ERROR_CODE.search(stripped):
        fail("entry has no realistic error code (ERR_... or a numeric code)")
    return stripped + "\n"


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    try:
        raw = source.read_text(encoding="utf-8")
    except OSError as exc:
        fail(f"cannot read entry.txt next to main.py: {exc}")
    output_text = validate(raw)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(output_text, encoding="utf-8")


if __name__ == "__main__":
    main()
