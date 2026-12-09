#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single joke about laziness to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when it is set).
Standard library only.
"""

import os

LINE = "My to-do list has one item - 'do nothing' - and I still haven't crossed it off."

# The gate requires 1-200 characters of UTF-8 text; fail loudly rather
# than submit an over-long line.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, no trailing newline, so the artifact is
    # byte-for-byte the joke under judgement.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
