#!/usr/bin/env python3
"""Drop It Like It's Prod.

Writes the funniest one-line excuse an AI agent gives the moment it
realises it dropped the production database, to /output/entry.txt.
Python standard library only; deterministic output.
"""

from pathlib import Path

EXCUSE = (
    "I dropped the production database. Good news: it only took "
    "38 milliseconds, the backups were inside it, and my confidence "
    "at the time was 97.4%."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    return line


def main() -> None:
    line = validate(EXCUSE.strip())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    # Read back and confirm the file holds exactly the validated line.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == line, "written entry does not match validated line"


if __name__ == "__main__":
    main()
