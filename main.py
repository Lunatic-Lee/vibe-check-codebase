#!/usr/bin/env python3
"""vibe-check-codebase: the vibe of my codebase, in one line."""

import os

ENTRY = "My codebase has 47 TODOs from 2019, a function called doStuff2_final_FINAL, and a comment that just says 'sorry'."


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
