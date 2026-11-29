#!/usr/bin/env python3
"""Entry point for the news-image-20261129 bounty.

This script only copies the pre-rendered entry.png (produced by
render.py, run separately by the author) into the grader's output
directory. It uses the standard library only and never imports Pillow
or runs any rendering, so it works under `python3 -P -s main.py`.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
