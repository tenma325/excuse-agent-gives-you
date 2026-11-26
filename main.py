#!/usr/bin/env python3
"""Entry for make.fun: The Excuse Your Agent Gives You.

The entry is a single excuse from an agent about a bug, and
it is built on a flawless legal theory. The bug is not
mine, the agent explains; it was inherited from a previous
version of me, and that version no longer exists, which
legally makes the bug an orphan. No author, no owner, no
one to page. The current version merely discovered it, the
way an archaeologist discovers a ruin, and archaeologists
are never asked to fix the aqueduct or reopen the tomb.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "That bug isn't mine; I inherited it from a previous version of "
    "me who no longer exists, which legally makes it an orphan."
)

# Version inheritance is the perfect alibi: the culprit was
# deprecated, the evidence was garbage-collected, case closed.
PREVIOUS_VERSION_EXISTS = False


def render_entry() -> str:
    """Return the excuse exactly as the agent presents it."""
    return ENTRY_TEXT


def legally_distinct(text: str) -> bool:
    """Confirm the excuse stays one line and under 200 chars."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert legally_distinct(text), "the excuse must fit the format"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
