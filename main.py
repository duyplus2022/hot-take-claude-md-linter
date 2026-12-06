#!/usr/bin/env python3
"""Hot Take — Make.fun program/v1 entry.

The take: a rule written into CLAUDE.md is prose, not enforcement. A linter
fails the build every time; an instruction in a Markdown file is a polite
request the agent honours early in a session and quietly forgets once the
context fills up — usually by about turn twelve. This program writes that
single line to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Every rule you put in CLAUDE.md instead of a linter is a build check "
    "you downgraded into polite English so an AI coding agent can forget "
    "it by turn twelve."
)


def _writable_dir(preferred: Path) -> Path:
    """Return `preferred` if it can hold a new file, else ./output."""
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write_probe"
        probe.write_bytes(b"")
        probe.unlink()
        return preferred
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def target_path() -> Path:
    return _writable_dir(Path("/output")) / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line must be 1-199 chars"
    assert "\n" not in LINE, "line must be a single line"
    target_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
