#!/usr/bin/env python3
"""Copy the rendered 4 Dec 2026 front page out (stdlib only, no PIL)."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(DST_DIR, "entry.png"))


if __name__ == "__main__":
    main()
