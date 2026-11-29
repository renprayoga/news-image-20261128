"""news-image-20261128 entry: write the front-page image to /output/entry.png.

The image is drawn at build time by render.py and shipped in this repo as
entry.png; this program only copies it, using the standard library, so it
runs identically in the grader sandbox: no network, no dependencies, and
two runs write byte-identical output.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing from repo", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
