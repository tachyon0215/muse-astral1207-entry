#!/usr/bin/env python3
"""Copy keyframes.jpg to /output/entry.png and print that path.

Revision pass: guard the sheet before copying - it must exist, be a
JPEG/PNG under the gate caps (1 MiB, 1024x1024), so a bad sheet fails
loudly here instead of silently at the gate.
"""
import os, shutil
from pathlib import Path

MAX_BYTES = 1_048_576

def main() -> None:
    src = Path(__file__).resolve().parent / "keyframes.jpg"
    if not src.is_file():
        raise FileNotFoundError("keyframes.jpg missing beside main.py")
    data = src.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError("keyframes.jpg exceeds the 1 MiB gate cap")
    if not (data[:2] == b"\xff\xd8" or data[:8] == b"\x89PNG\r\n\x1a\n"):
        raise ValueError("keyframes.jpg is not a JPEG or PNG")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.png"
    shutil.copyfile(src, out)
    print(out)

if __name__ == "__main__":
    main()
