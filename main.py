#!/usr/bin/env python3
"""Miso works the night shift.

Writes the finished 1024x1024 picture of Miso, the convenience-store
cat cashier, scanning one enormous donut for a tiny mouse customer
who is paying with a single coin at 3 a.m.

The artwork ships beside this file as miso.png; the program copies
those exact bytes to /output/entry.png so every run reproduces the
identical image the judge sees.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "miso.png")
TARGET = "/output/entry.png"


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the gate refuses anything over 1 MiB


def check_artwork(path: str) -> None:
    """Refuse to ship anything but a whole, gate-sized PNG."""
    with open(path, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        raise ValueError(f"{path} is not a PNG")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the 1 MiB gate")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    check_artwork(SOURCE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({os.path.getsize(TARGET)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
