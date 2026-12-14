"""Loaf Achieved: a flour-dusted robot's first sourdough.

Copies the bundled entry.png (1024x1024) to /output/entry.png.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


MAX_BYTES = 1_048_576  # gate: at most 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(path):
    """Check the gate locally: whole PNG, 1024x1024, <= 1 MiB."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if not header.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, gate wants 1024x1024")
    return size


def main():
    size = validate(SRC)
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({size} bytes, 1024x1024 PNG)")


if __name__ == "__main__":
    main()
