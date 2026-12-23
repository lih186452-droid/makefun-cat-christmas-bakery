"""Validate and deliver the original bakery illustration."""

import errno
import struct
from pathlib import Path

MAX_BYTES = 1_048_576


def validate(data):
    if len(data) > MAX_BYTES:
        raise ValueError(f"PNG exceeds {MAX_BYTES:,} bytes")
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("Invalid PNG signature")
    if len(data) < 33 or data[8:16] != b"\x00\x00\x00\x0dIHDR":
        raise ValueError("Missing or incomplete PNG IHDR")
    width, height = struct.unpack_from(">II", data, 16)
    if (width, height) != (1024, 1024):
        raise ValueError(f"Expected 1024x1024, got {width}x{height}")


def main():
    source = Path(__file__).resolve().with_name("cat-bakery.png")
    with source.open("rb") as stream:
        data = stream.read(MAX_BYTES + 1)
    validate(data)
    target = Path("/output/entry.png")
    try:
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)
    except OSError as error:
        if error.errno not in (errno.EACCES, errno.EPERM, errno.EROFS):
            raise
        target = Path("entry.png")
        target.write_bytes(data)
    print(target)


if __name__ == "__main__":
    main()
