#!/usr/bin/env python3
"""Write the bounty entry text to the output directory.

Reads entry.txt beside this script, validates it against the gate
limits (UTF-8, 1-1000 characters, not only whitespace), and writes
it plus a trailing newline to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry source is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    text = text.rstrip("\r\n")
    if not text.strip():
        print("error: entry text is empty or only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"error: entry text must be 1-1000 characters, got {len(text)}", file=sys.stderr)
        return 1
    output = text + "\n"
    if len(output) > 1000:
        print(f"error: output with trailing newline would be {len(output)} characters, over the 1000 limit", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(output, encoding="utf-8")
    except OSError as exc:
        print(f"error: could not write output: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
