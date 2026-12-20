#!/usr/bin/env python3
"""Deny everything: copy the cat picture to /output/entry.png."""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    shutil.copyfile(HERE / "cat.jpg", target)
    data = target.read_bytes()
    if len(data) > 1048576:
        raise SystemExit(f"entry too big: {len(data)} bytes")
    if data[:2] != b"\xff\xd8":
        raise SystemExit("entry is not a JPEG")
    width = height = None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        if data[i + 1] in (0xC0, 0xC2):
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            break
        i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    if not width or width > 1024 or height > 1024:
        raise SystemExit(f"bad dimensions: {width}x{height}")
    print(f"{target} {len(data)} bytes {width}x{height}")


if __name__ == "__main__":
    main()
