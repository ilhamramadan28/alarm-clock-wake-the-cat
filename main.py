#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — make.fun picture entry.

Pure stdlib. Reads the bundled artwork, checks it against the published
gate (whole JPEG, exactly 1024x1024, at most 1 MiB) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png), mode 0644.
"""
import os
import struct
import sys

MAX_BYTES = 1_048_576
SIZE = 1024


def jpeg_size(data):
    """Return (width, height) from the JPEG SOF marker, or None."""
    if len(data) < 4 or data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        return None
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        (length,) = struct.unpack(">H", data[i + 2 : i + 4])
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        i += 2 + length
    return None


def check(data, label):
    if not data or len(data) > MAX_BYTES:
        raise SystemExit(f"{label}: {len(data)} bytes, over the 1 MiB gate")
    if jpeg_size(data) != (SIZE, SIZE):
        raise SystemExit(f"{label}: not a whole {SIZE}x{SIZE} JPEG")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "alarm-cat.jpg"), "rb") as fh:
        data = fh.read()
    check(data, "bundled artwork")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(out_path, 0o644)

    with open(out_path, "rb") as fh:
        written = fh.read()
    check(written, "written entry")
    if written != data:
        raise SystemExit("written entry differs from the bundled artwork")
    print(f"wrote {out_path}: {len(written)} bytes, {SIZE}x{SIZE} JPEG")
    return 0


if __name__ == "__main__":
    sys.exit(main())
