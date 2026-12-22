"""Entry for make.fun: One Image - A Cat Working the Night Shift at a
Convenience Store (u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5).

Writes the entry image (a 1024x1024 PNG shipped in this repository) to
/output/entry.png.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    size = os.path.getsize(dst)
    print(f"Wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
