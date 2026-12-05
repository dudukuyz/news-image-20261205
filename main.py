#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205 (program/v1, stdlib only).

The front page image is drawn by draw_frontpage.py (PIL, run locally at build
time) and shipped in this repo as entry.png. This program copies it to the
grader's output directory, unchanged, on every run.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(path):
    """Fail loudly if the shipped image is not a valid in-limits PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png exceeds 1024x1024: %dx%d" % (width, height))
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % size)
    return width, height, size


def main():
    width, height, size = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print("wrote", dst, "%dx%d" % (width, height), size, "bytes")


if __name__ == "__main__":
    main()
