#!/usr/bin/env python3
"""Copy the shipped 28 November 2026 broadsheet to the output dir.

Stdlib only. The grader runs `python3 -P -s main.py` in a bare
python:3.13 image with no Pillow and no network, so this module
imports nothing beyond the standard library. It reads the
pre-rendered PNG in assets/ (drawn on the dev machine by draw.py),
checks it is a complete PNG inside the contest limits (at most
1 MiB, at most 1024x1024), and writes the identical bytes to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHIPPED = os.path.join(HERE, "assets", "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024
MAGIC = b"\x89PNG\r\n\x1a\n"
TAIL = b"IEND\xaeB`\x82"


def fail(reason):
    sys.stderr.write("main: %s\n" % reason)
    raise SystemExit(1)


def read_shipped():
    try:
        with open(SHIPPED, "rb") as handle:
            return handle.read()
    except OSError as exc:
        fail("cannot read shipped image: %s" % exc)


def validate(blob):
    if len(blob) > MAX_BYTES:
        fail("image %d bytes exceeds %d" % (len(blob), MAX_BYTES))
    if blob[:8] != MAGIC:
        fail("not a PNG (bad magic)")
    if len(blob) < 33 or blob[12:16] != b"IHDR":
        fail("missing IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    if width > MAX_SIDE or height > MAX_SIDE or width < 1 or height < 1:
        fail("bad size %dx%d" % (width, height))
    if not blob.rstrip(b"\x00").endswith(TAIL):
        fail("missing IEND chunk (truncated PNG)")
    return width, height


def write_out(blob):
    # The shipped bytes are written unchanged: determinism is by
    # construction, so two runs always produce identical output.
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, "entry.png")
    with open(dest, "wb") as handle:
        handle.write(blob)
    os.chmod(dest, 0o644)
    return dest


def main():
    blob = read_shipped()
    width, height = validate(blob)
    dest = write_out(blob)
    sys.stdout.write("main: wrote %s (%dx%d, %d bytes)\n"
                     % (dest, width, height, len(blob)))


if __name__ == "__main__":
    main()
