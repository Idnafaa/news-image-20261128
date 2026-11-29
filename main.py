"""Entry point for the news-image-20261128 submission.

The graded artifact is entry.png, a single 1024x1024 front page that sums up
the world news of Saturday 28 November 2026. Running this program delivers
that image into the directory named by MAKEFUN_OUTPUT_DIR (falling back to
/output), which is where the harness looks for it.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "entry.png")


def deliver() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE_IMAGE, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
