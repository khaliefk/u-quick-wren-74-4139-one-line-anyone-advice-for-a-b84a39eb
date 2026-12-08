#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt."""

import os

ENTRY = "You don't need a new life today; make tea, open the curtains, and finish one small thing."


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 120, "entry must be 1 to 120 characters"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
