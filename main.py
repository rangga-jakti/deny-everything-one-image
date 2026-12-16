#!/usr/bin/env python3
"""Emit the Deny Everything cartoon as the entry image.

The picture shows a golden retriever perched upright and very dignified
inside the hollow left by a sofa cushion that has burst apart. Springs
stick out of the wreckage and white stuffing floats all around, with
the cloud behind the dog's head reading as a saintly halo. Its chin is
lifted, its eyes slide sideways, and one front paw rests proudly on
its chest. A blob of stuffing sits on top of its head, completely
ignored. The pose denies everything.

Running this script copies the bundled JPEG next to it to entry.png in
the output folder named by MAKEFUN_OUTPUT_DIR (default /output).
Only the Python standard library is used.
"""

import os
import shutil
from pathlib import Path

ONE_MIB = 1024 * 1024


def check_jpeg(path):
    """Assert that path holds a JPEG no larger than one mebibyte."""
    data = path.read_bytes()
    assert data[:2] == b"\xff\xd8", f"{path} does not start like a JPEG"
    assert data[-2:] == b"\xff\xd9", f"{path} does not end like a JPEG"
    assert len(data) <= ONE_MIB, f"{path} is {len(data)} bytes, over 1 MiB"
    return len(data)


def main():
    source = Path(__file__).resolve().parent / "cartoon.jpg"
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"

    check_jpeg(source)
    shutil.copyfile(source, target)

    size = check_jpeg(target)
    print(f"wrote {target} ({size} bytes)")


if __name__ == "__main__":
    main()
