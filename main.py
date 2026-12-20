#!/usr/bin/env python3
"""Emit the competition artifact: the alarm clock's one-line text after the fifth snooze.

The entry is the single line held in entry.txt. This program writes those exact
bytes to <output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR or /output.
It is fully deterministic: identical bytes on every run, no newline appended.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
