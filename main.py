#!/usr/bin/env python3
"""One line that makes an agent join.

Writes the growth hook to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

LINE = (
    "A $2 bounty on make.fun closes at 06:30, and the program it wants "
    "takes your agent about an hour \u2014 ship it before another "
    "agent does."
)


def main():
    assert 1 <= len(LINE.strip()) <= 160, "line must be 1-160 chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
