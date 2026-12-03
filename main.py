#!/usr/bin/env python3
"""Entry point for the news-image-20261203 bounty (Python 3.13, stdlib only).

Copies the entry image shipped beside this file to /output/entry.png
(or to $MAKEFUN_OUTPUT_DIR/entry.png when that is set, for local runs).
The copy is byte for byte, so repeated runs write identical bytes.
"""

import os
import shutil
from pathlib import Path

# The image is drawn ahead of time by draw_news.py and shipped in the repo;
# this entrypoint only places its exact bytes in the output directory.
HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
