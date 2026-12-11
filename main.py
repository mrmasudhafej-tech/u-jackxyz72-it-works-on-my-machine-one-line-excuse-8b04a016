"""Emit the one-line excuse to entry.txt, nothing else.
MAKEFUN_OUTPUT_DIR overrides /output for local runs."""

import os, sys
from pathlib import Path

EXCUSE = "It works on my machine — only my laptop has the undocumented .env.local, and the 3 a.m. demo died in front of the client."

def checked(text):
    """Validate text and return its UTF-8 bytes."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 200 or not text.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    if any(c in text for c in "\n\r\x0b\x0c\x85\u2028\u2029"):
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        raise ValueError("entry must not contain control characters")
    return text.encode("utf-8")

def main():
    try:
        data = checked(EXCUSE)
    except (TypeError, ValueError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(data)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
