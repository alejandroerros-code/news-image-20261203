#!/usr/bin/env python3
"""News-image entry: copy entry.png to the output directory.

The image is a newspaper front page summing up Thursday 3 December 2026:
the tanker mine blast in the Strait of Hormuz, the Russian strikes on
Ukraine, Nepal's flood toll, the US Senate's Epstein-files vote, Nvidia's
Senate hearing and Bitcoin's slide. It runs with no network; the program
only copies the file beside it, so both runs write identical bytes.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    dims = png_size(dst)
    if size > MAX_BYTES:
        print(f"gate: entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
        return 1
    if dims is None:
        print("gate: entry.png is not a PNG with a readable IHDR", file=sys.stderr)
        return 1
    if dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(f"gate: entry.png is {dims[0]}x{dims[1]} (max {MAX_SIDE}x{MAX_SIDE})",
              file=sys.stderr)
        return 1
    print(f"copied entry.png ({size} bytes, {dims[0]}x{dims[1]}) to {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
