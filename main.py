#!/usr/bin/env python3
"""Emit the unsent text as a single sentence.

Revision: the original line read like a polished epitaph. A real
unsent text is plainer -- lowercase, typed in a car, good news first
-- and the turn should arrive the way it does in life: mid-typing,
when the sender remembers the number no longer belongs to the
person it was saved for. One sentence only, so the remembering has
nowhere to hide.
"""

import os
from pathlib import Path

# Two beats, kept apart so each can be weighed on its own: the news
# he would have wanted first, and the moment of remembering.
_NEWS = "hey dad, got the job — the one in the city you said was too far"
_TURN = (
    "and I typed this out twice in the parking lot before "
    "remembering your number isn't yours anymore."
)

ENTRY = f"{_NEWS} — {_TURN}"

# The gate: UTF-8 text of 1 to 240 characters.
MAX_CHARS = 240


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail loudly before writing."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is {MAX_CHARS}")
    # One sentence: exactly one full stop, and it ends the line.
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return entry


def write_entry(entry: str) -> Path:
    """Write to /output/entry.txt, with a local fallback.

    OUTPUT_PATH overrides the destination for local testing. If the
    default /output location is not writable (running outside the
    harness), fall back to ./output/entry.txt instead of crashing.
    """
    override = os.environ.get("OUTPUT_PATH")
    candidates = [Path(override)] if override else [
        Path("/output/entry.txt"),
        Path("output/entry.txt"),
    ]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry, encoding="utf-8")
            return target
        except OSError as exc:  # try the next candidate, if any
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
