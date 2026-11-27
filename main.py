#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun entry.

Writes exactly one word, the entrant's Wi-Fi name, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, stdlib only.
"""

import os
from pathlib import Path

ENTRY = "Diva"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
