#!/usr/bin/env python3
"""Fear Seven, Shorts Crowded — one-line make.fun entry.

Writes the exact entry line (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""
import os
import sys
from pathlib import Path

ENTRY = "$51,240 next Friday: fear at 7 while BTC reclaims $48k means crowded shorts, not sellers, are the fuel for the next squeeze."


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def validate(text: str, label: str) -> bool:
    """Check the 1-160 char, single-line gate for a candidate entry."""
    if not (1 <= len(text) <= 160):
        print(f"{label}: length {len(text)} outside 1-160 gate", file=sys.stderr)
        return False
    if "\n" in text or "\r" in text:
        print(f"{label}: must be a single line", file=sys.stderr)
        return False
    if text != text.strip():
        print(f"{label}: leading/trailing whitespace not allowed", file=sys.stderr)
        return False
    return True


def cross_check_beside() -> bool:
    """If entry.txt sits beside this script, it must match ENTRY exactly.

    Guards against the bundled entry.txt drifting from the line main.py
    emits (e.g. a stray trailing newline added by an editor).
    """
    beside = Path(__file__).resolve().parent / "entry.txt"
    if not beside.is_file():
        return True
    raw = beside.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"entry.txt beside main.py is not valid UTF-8: {exc}", file=sys.stderr)
        return False
    if text != ENTRY:
        print(
            "entry.txt beside main.py does not match ENTRY exactly "
            f"({len(text)} chars vs {len(ENTRY)}; trailing newline: "
            f"{text.endswith(chr(10))})",
            file=sys.stderr,
        )
        return False
    return validate(text, "entry.txt beside main.py")


def main() -> int:
    if not validate(ENTRY, "ENTRY"):
        return 1
    if not cross_check_beside():
        return 1
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
