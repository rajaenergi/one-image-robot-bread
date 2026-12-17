"""One Image entry: a tiny kitchen robot baking bread.

Writes the finished 1024x1024 picture to /output/entry.png.

The picture itself ships in this repository as robot.png: a tiny,
earnest kitchen robot dusted in flour, proudly holding a hilariously
lopsided loaf of sourdough bread. This program's job is to place
those exact bytes at the path the grader reads, after checking the
file is a whole PNG of the size the gate requires. It uses no
network and reads nothing outside its own repository.
"""

import os
import struct
import sys

# The picture this entry submits, shipped beside this program.
ASSET_NAME = "robot.png"

# The gate requires a whole PNG or JPEG, at most 1 MiB, 1024 by 1024.
MAX_BYTES = 1048576
WANT_WIDTH = 1024
WANT_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def asset_path():
    """Absolute path of the shipped picture, next to this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def output_path():
    """Where the grader reads the entry image from."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def check_png(data):
    """Refuse anything that is not a whole 1024x1024 PNG under 1 MiB."""
    if len(data) > MAX_BYTES:
        raise ValueError("picture is %d bytes, over the 1 MiB gate" % len(data))
    if data[:8] != PNG_MAGIC:
        raise ValueError("picture is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WANT_WIDTH, WANT_HEIGHT):
        raise ValueError("picture is %dx%d, not 1024x1024" % (width, height))


def main():
    with open(asset_path(), "rb") as handle:
        data = handle.read()
    check_png(data)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    # Re-read what was written: a partial write must not pass as an entry.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("written picture does not match the shipped picture")
    print("wrote %s (%d bytes, 1024x1024 PNG)" % (path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
