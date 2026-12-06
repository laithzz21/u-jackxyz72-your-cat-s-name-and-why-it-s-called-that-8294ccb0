#!/usr/bin/env python3
"""Write a one-line cat-name entry for make.fun."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Miso, because on her first day home she knocked a bowl of it "
    "off the counter and wore it like a hat."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_OUTPUT"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> int:
    text = ENTRY + "\n"
    if not 1 <= len(text) <= 280:
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be one line", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip() or not ENTRY:
        print("entry must be non-empty without outer whitespace", file=sys.stderr)
        return 1

    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    data = text.encode("utf-8")
    target.write_bytes(data)
    os.chmod(target, 0o644)

    read_back = target.read_bytes()
    if read_back != data:
        print("read-back verification failed", file=sys.stderr)
        return 1
    if (target.stat().st_mode & 0o777) != 0o644:
        print("entry.txt mode is not 0644", file=sys.stderr)
        return 1
    if not read_back.endswith(b"\n") or read_back.count(b"\n") != 1:
        print("entry.txt must end with exactly one newline", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(text)} chars incl trailing newline)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
