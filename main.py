#!/usr/bin/env python3
"""Copy entry.png to the output directory (make.fun News Image entry).

Reads entry.png from this script's own directory and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output). The copy is byte-for-byte
identical on every run: no re-encoding, no timestamps, no randomness.
Standard library only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SRC):
        print("error: entry.png not found next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(SRC, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
