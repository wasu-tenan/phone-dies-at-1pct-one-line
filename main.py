#!/usr/bin/env python3
"""Write one funny line about a phone dying at 1% battery to entry.txt.

Deterministic, stdlib only, no network. Output directory: --output, else
$MAKEFUN_OUTPUT_DIR, else /output.
"""

import argparse
import os
import sys

LINE = "My phone died at 1% while I typed the most important text of my life: 'on my way'."

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
