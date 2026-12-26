#!/usr/bin/env python3
"""Write the octopus ramen chef illustration to the grader's output folder.

The finished 1024x1024 illustration ships beside this script as entry.png
(JPEG data inside a .png name; the gate accepts PNG or JPEG by content).
This program copies it to $MAKEFUN_OUTPUT_DIR, or /output when unset.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def image_kind(head: bytes) -> str:
    if head.startswith(PNG_MAGIC):
        return "png"
    if head.startswith(JPEG_MAGIC):
        return "jpeg"
    return "unknown"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"error: missing illustration at {SOURCE}", flush=True)
        return 1

    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, "entry.png")
    shutil.copyfile(SOURCE, dest)

    with open(dest, "rb") as fh:
        head = fh.read(8)
    kind = image_kind(head)
    if kind == "unknown":
        print("warning: written file is neither PNG nor JPEG by magic bytes", flush=True)
        return 1
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes, {kind})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
