#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of warm, actionable advice for someone starting
over to /output/entry.txt.

Python 3.13, standard library only.
"""

import os

ENTRY = "Finish one small thing today, and let that tiny win remind you who you still are."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > 120:
        raise SystemExit(f"entry line is {len(line)} chars, over the 120-char limit")
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)
    print(f"chars: {len(line)}")


if __name__ == "__main__":
    main()
