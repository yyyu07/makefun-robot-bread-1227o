#!/usr/bin/env python3
"""Entry: One Image - A Friendly Robot Trying to Bake Bread.

Validates entry.png (PNG signature + 1024x1024) and, when
MAKEFUN_OUTPUT_DIR is set, copies it there as image.png and entry.png.
Standard library only.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)


def png_dimensions(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    # IHDR chunk: width and height are big-endian uint32 at offsets 16 and 20.
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1

    size = png_dimensions(src)
    if size != EXPECTED_SIZE:
        print(f"unexpected dimensions {size}, expected {EXPECTED_SIZE}",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        for name in ("image.png", "entry.png"):
            shutil.copyfile(src, os.path.join(out_dir, name))
        print(os.path.join(out_dir, "image.png"))
    else:
        print(src)
    return 0


if __name__ == "__main__":
    sys.exit(main())
