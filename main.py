"""Writes one self-incriminating bug-report subject line."""

import os

LINE = "Bug: the app did exactly what I told it to do, immediately, without asking if I was serious"


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 200, "the entry must fit the 200-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
