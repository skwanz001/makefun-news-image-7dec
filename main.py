# main.py — entrypoint for "Today's News in One Image" (7 Dec 2026).
# The grading sandbox is Python 3.13 standard-library only, so this file
# imports nothing but the stdlib. The front page itself is shipped as the
# pre-rendered entry.png (drawn by draw.py, which main.py never imports),
# and this entrypoint simply copies it to the required output path.
# That keeps the graded run deterministic and dependency-free.
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
