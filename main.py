#!/usr/bin/env python3
"""Write one line: the sharpest one-line commit message for a Friday
5 PM hotfix.

A Friday 5 PM deploy ate production; it was reverted, the pipeline is
green, and the author is going home. Real commit subject format, with
the joke carried by the hour itself.
"""
import os

ENTRY = "fix: Friday 5pm deploy ate prod; reverted, pipeline green, going home"

# The entry is one line, exactly 69 characters, with no trailing newline.
# Real `fix:` subject format: what broke (deploy ate prod), that it is
# fixed (reverted, pipeline green), and the punchline is the hour — Friday
# 5 PM, going home.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 100 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
