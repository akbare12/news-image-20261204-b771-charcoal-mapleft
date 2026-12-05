#!/usr/bin/env python3
"""Entry point: copy the rendered entry.png into the output directory.

Standard library only — the grader image has no Pillow. The image itself
is rendered at build time by gen.py and committed as entry.png.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(dst, os.path.getsize(dst))


if __name__ == "__main__":
    main()
