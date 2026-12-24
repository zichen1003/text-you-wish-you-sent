#!/usr/bin/env python3
"""Write the one-sentence entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "hey dad, I got the job in the city you said was too far and sat in "
    "the parking lot rehearsing how to tell you before I remembered "
    "there's no number to call anymore."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
