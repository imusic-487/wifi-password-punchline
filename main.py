#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt
(the directory named by MAKEFUN_OUTPUT_DIR), falling back to a
repo-relative output/ directory only if that fails.
"""

import os
import sys

JOKE = "I changed my Wi-Fi password to something unguessable. Now I have to guess it too."


def main() -> int:
    text = JOKE.strip() + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    try:
        if not out_dir:
            raise OSError("MAKEFUN_OUTPUT_DIR is not set")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
