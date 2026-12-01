#!/usr/bin/env python3
"""One Funny Line entry for make.fun.

Writes a single short funny line to /output/entry.txt, the file the
grader reads. Pure standard library; no network, no arguments.

Run exactly as the server does:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

LINE = "I asked AI to write my apology. It apologized first, then billed me for the emotional labour."


def main() -> None:
    # The gate requires 1-200 characters: fail loudly rather than
    # writing an entry the judge will never see.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line must be 1-200 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
