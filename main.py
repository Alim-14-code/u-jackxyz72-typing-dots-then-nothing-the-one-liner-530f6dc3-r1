#!/usr/bin/env python3
"""One-liner contest entry writer."""

import os

LINE = "I reheated my tea twice while your typing dots blinked for six minutes; the version you deleted liked me more than you do."

MAX_CHARS = 140


def main():
    # Guard: the entry must be a single line of at most 140 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over {MAX_CHARS}"

    out_dir = "/output"
    out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(out_dir, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    with open(out_path, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()
    print(len(LINE))      # char count, excluding newline
    print(len(lines))     # line count
    print(lines[0])       # content


if __name__ == "__main__":
    main()
