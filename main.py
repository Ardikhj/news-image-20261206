"""Entry point for the news-image-20261206 make.fun bounty.

The image was rendered at build time and ships in this repository as
entry.png. At grade time this program only copies it to the output
directory: no rendering, no network, no third-party packages, just the
standard library, so it runs identically in the bare grading sandbox.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise RuntimeError("entry.png copy is incomplete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
