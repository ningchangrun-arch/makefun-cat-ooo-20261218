"""Cat's Out-of-Office: emit one auto-reply line.

The joke is built from a cat's real calendar rather than a generic
apology: a sunbeam treated like a booked meeting, property damage
scheduled to the minute, and the one appointment every cat owner
knows cannot be moved. The support-ticket framing turns the human's
most urgent request (dinner) into paperwork that can safely wait
behind a nap, which is exactly how a cat would run an inbox.
"""

import os
from pathlib import Path

# Kept under the competition's 200-character gate with room to spare.
LINE = (
    "Out of office until Monday: sunbeam booked 9-3, mug-knocking at 3:04, "
    "face-sitting at 4:47 a.m. Your ticket #0001 (feed me) will be answered "
    "after my third nap. Urgent? Shake treats."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the trimmed line, or raise if it breaks the format rules."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if any(mark in cleaned for mark in ("\n", "\r", "\t")):
        raise ValueError("entry must be a single line with no tabs")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    cleaned.encode("utf-8")  # raises if not encodable
    return cleaned


def main() -> None:
    line = validate(LINE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, written to {target})")


if __name__ == "__main__":
    main()
