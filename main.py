"""Entry program for make.fun bounty news-image-20261128.

"Sum up 28 November's world news in one image": the poster in
entry.png (rendered from index.html by render.py) is copied to the
output directory the grader reads: $MAKEFUN_OUTPUT_DIR/entry.png
when set, else /output/entry.png.

Python 3 standard library only. No network. Deterministic.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png is missing beside main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        print("copied entry.png has the wrong size", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
