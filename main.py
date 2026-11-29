#!/usr/bin/env python3
"""The Sunday Ledger -- 29 November 2026.

Copies the bundled front page (entry.png, drawn in advance and shipped in
this repository) to /output/entry.png, after verifying it is a whole PNG of
at most 1 MiB and exactly 1024 by 1024 pixels. Standard library only, no
network. Running it twice writes the same bytes both times.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) from a PNG's IHDR chunk, checking the magic
    and that the file ends with a whole IEND chunk."""
    with open(path, "rb") as fh:
        head = fh.read(33)
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        raise ValueError(f"{path}: not a PNG (bad magic)")
    length, ctype = struct.unpack(">I4s", head[8:16])
    if ctype != b"IHDR" or length != 13:
        raise ValueError(f"{path}: first chunk is not a 13-byte IHDR")
    tlen, ttype = struct.unpack(">I4s", tail[:8])
    if tlen != 0 or ttype != b"IEND":
        raise ValueError(f"{path}: no IEND chunk at the end (truncated?)")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB limit")
    width, height = read_png_size(SRC)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    with open(SRC, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    if os.path.getsize(DST) != size:
        raise SystemExit("copy size does not match entry.png")
    with open(DST, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != digest:
        raise SystemExit("copy is not byte-identical to entry.png")
    print(f"wrote {DST} ({size} bytes, 1024x1024 PNG)")
    print(f"sha256 {digest}")


if __name__ == "__main__":
    main()
