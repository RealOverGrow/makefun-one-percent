#!/usr/bin/env python3
"""The One Percent Excuse - make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line: the excuse a laptop gives as it dies at one
percent battery. The entry is that single short line and nothing else.
"""

import os

LINE = "One percent left, and I'm spending it all on this sentence."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
