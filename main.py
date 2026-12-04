#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261204.

Copies the bundled front-page image to the output directory as
entry.png. Standard library only; writes identical bytes on every run.
"""
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024
MAX_EDGE = 1024


def check_png(data):
    """Walk every PNG chunk, verifying CRCs and the IHDR limits."""
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.exit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        sys.exit("entry.png exceeds 1 MiB")
    pos = 8
    seen_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        chunk = data[pos + 8:pos + 8 + length]
        crc = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        if zlib.crc32(kind + chunk) & 0xFFFFFFFF != crc:
            sys.exit("entry.png has a bad chunk CRC")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", chunk[:8])
            if width > MAX_EDGE or height > MAX_EDGE:
                sys.exit("entry.png exceeds 1024x1024")
        if kind == b"IEND":
            seen_iend = True
            break
        pos += 12 + length
    if not seen_iend:
        sys.exit("entry.png is truncated")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.png")


def main():
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    check_png(data)
    with open(dest, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
