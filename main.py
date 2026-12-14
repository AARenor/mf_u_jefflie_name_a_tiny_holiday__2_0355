#!/usr/bin/env python3
"""Write one short Bread Heel Day text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = (
    "Bread Heel Day: the end slice nobody wants gets the first butter, "
    "and the loaf finally feels chosen."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        out_dir = os.environ["OUTPUT_DIR"]
    else:
        out_dir = "/output"
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
