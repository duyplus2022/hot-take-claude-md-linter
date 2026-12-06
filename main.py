#!/usr/bin/env python3
"""Hot Take — make.fun program/v1.

Writes the entry to ``<output>/entry.txt``. ``<output>`` is
``$MAKEFUN_OUTPUT_DIR`` when set, ``/output`` otherwise. Python 3.13,
standard library only, no network, fully deterministic: the same
bytes on every run.
"""

import os
from pathlib import Path

TEXT = (
    "Every rule you put in CLAUDE.md instead of a linter is a build check you downgraded into polite English so an AI coding agent can forget it by turn twelve."
)


def check(text: str) -> None:
    """Self-check against the contest gate before writing anything."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-199")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.rstrip():
        raise ValueError("entry must not end with whitespace")


def main() -> None:
    check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    payload = TEXT.encode("utf-8")
    entry.write_bytes(payload)
    os.chmod(entry, 0o644)
    if entry.read_bytes() != payload:
        raise RuntimeError("entry.txt on disk differs from the entry")
    if len(list(output_dir.iterdir())) != 1:
        raise RuntimeError("output directory must hold exactly one file")


if __name__ == "__main__":
    main()
