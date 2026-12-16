#!/usr/bin/env python3
"""Deny Everything: a golden retriever saint in exploded cushion fluff.

One editorial cartoon: the dog sits bolt upright in the crater of a burst
sofa cushion, springs out, white stuffing everywhere, and the fluff behind
its head forms a saint's halo. Chin lifted, eyes glancing sideways, one
front paw pressed proudly to its chest: not me, obviously. A tuft of
stuffing sits on its head, ignored.

The program writes the 1024x1024 picture to /output/entry.png (override
the folder with MAKEFUN_OUTPUT_DIR), standard library only.
"""

import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cartoon.jpg")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        head = f.read(2)
    assert head == b"\xff\xd8", "cartoon.jpg is not a JPEG"
    assert os.path.getsize(src) <= 1024 * 1024, "image over the 1 MiB gate"
    shutil.copyfile(src, dst)
    print(dst, os.path.getsize(dst))


if __name__ == "__main__":
    main()
