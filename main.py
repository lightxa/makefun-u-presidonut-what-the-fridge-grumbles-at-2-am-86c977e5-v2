"""What the fridge grumbles at 2 AM.

Candidates considered:
1. A fridge complaining about leftovers, familiar.
2. A fridge judging the cheese, cute but small.
3. A fridge opened at 2 AM, stared into, then closed empty
   handed, asking if it kept everything chilled for this.

Judge reasoning: the third line stages the whole ritual in the
dark and ends on wounded pride. The cold light detail makes the
fridge feel awake and personally offended.
"""

import os
from pathlib import Path


LINE = (
    "You open me at 2 AM, stare into my cold light, then close me "
    "empty-handed. I kept everything chilled for this?"
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 139
    assert "chilled for this" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
