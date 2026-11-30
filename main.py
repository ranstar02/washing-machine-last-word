#!/usr/bin/env python3
"""washing-machine-last-word: write the washing machine's one line to /output/entry.txt.

Deterministic: no randomness, no network, no secrets. The program writes
exactly one line (121 characters) and nothing else.
"""

import os

LINE = "I beep when I'm done — not to remind you, but because after 47 minutes of spinning your laundry, I deserve the last word."

DEFAULT_OUTPUT = "/output/entry.txt"


def main():
    line = LINE
    if not line or not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("line must be 1-280 characters, got %d" % len(line))

    out_path = os.environ.get("WASHER_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)

    # Read back and verify the file holds exactly the line we intended.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("verification failed: file content differs from LINE")
    if "\n" in written or "\r" in written:
        raise ValueError("verification failed: file is not a single line")

    print("%d characters" % len(line))
    print(line)


if __name__ == "__main__":
    main()
