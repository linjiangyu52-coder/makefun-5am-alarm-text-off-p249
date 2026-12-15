#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

The joke is built like a text from a cheerful, faintly smug appliance:
a polite greeting, an unexpected staffing problem (the rooster is sick),
and a final clause that only an alarm clock sitting beside the bed could
truthfully send. One line, no snooze-button material, ends with a period.
"""

import os
from pathlib import Path

# 108 characters: inside the 1-140 character gate, long enough for a
# setup and a punch, short enough to land on a half-asleep first read.
LINE = (
    "Good morning. The rooster called in sick, so I'm covering his shift, "
    "and unlike him, I know where you sleep."
)

MAX_CHARACTERS = 140


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the entry rules."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, over the limit")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    return line


def write_entry(line: str, output: Path) -> Path:
    """Write the validated line to the output path, creating folders."""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(line) + "\n", encoding="utf-8")
    return output


def main() -> None:
    # The harness reads /output/entry.txt; ENTRY_OUTPUT only exists so the
    # program can be smoke-tested locally without touching /output.
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    write_entry(LINE, output)


if __name__ == "__main__":
    main()
