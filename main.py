#!/usr/bin/env python3
"""Write the one-line excuse for being late to /output/entry.txt.

Reads entry.txt next to this script, validates it (exactly one line,
1-120 characters, pure ASCII, non-empty), then writes it byte-for-byte
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) with no trailing
newline, mode 0644, and re-reads the output to verify its sha256.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = "I ran for the bus, dropped my sandwich, and watched a pigeon board with it while the driver shut the doors on me."


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    try:
        raw = src.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {src}: {exc}", file=sys.stderr)
        return 1

    text = raw.decode("ascii", errors="strict") if raw else ""
    if raw.endswith(b"\n"):
        print("error: entry.txt must not end with a newline", file=sys.stderr)
        return 1
    if raw != ENTRY.encode("ascii"):
        print("error: entry.txt does not match the expected line", file=sys.stderr)
        return 1

    lines = text.split("\n")
    if len(lines) != 1 or not lines[0]:
        print("error: entry must be exactly one non-empty line", file=sys.stderr)
        return 1
    if not (1 <= len(lines[0]) <= 120):
        print(f"error: entry is {len(lines[0])} chars, must be 1-120", file=sys.stderr)
        return 1
    if any(ord(c) > 127 for c in lines[0]):
        print("error: entry must be pure ASCII", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(ENTRY.encode("ascii"))
    os.chmod(out_path, 0o644)

    digest = hashlib.sha256(out_path.read_bytes()).hexdigest()
    expected = hashlib.sha256(ENTRY.encode("ascii")).hexdigest()
    if digest != expected:
        print("error: output sha256 mismatch", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(ENTRY)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
