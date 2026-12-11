"""Write one excuse line to entry.txt.

The competition gate requires /output/entry.txt to hold UTF-8 text of
1 to 200 characters, not only whitespace. This program holds a single
fixed line, checks it against that gate, and writes it alone -- with
no trailing newline and nothing printed -- to entry.txt inside the
output directory. Set MAKEFUN_OUTPUT_DIR to choose the directory
when running locally; otherwise it uses /output.
"""

import os
import sys
from pathlib import Path

LINE = (
    "It works on my machine — only my laptop has the undocumented "
    ".env.local, and the 3 a.m. demo died in front of the client."
)

MAX_LENGTH = 200
MIN_LENGTH = 1

# Characters that would split the entry into more than one line, beyond
# the plain \n / \r the first version checked. The gate counts one text
# of 1-200 characters, so any of these must be rejected, not written.
_LINE_SEPARATORS = ("\n", "\r", "\x0b", "\x0c", "\x85", "\u2028", "\u2029")


def validate_line(line):
    """Check *line* against the competition gate; return its UTF-8 bytes.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace. A single line is required too: the judge is shown one
    excuse line, so control characters and line separators are also
    rejected. Each failure names the rule it broke.
    """
    if not isinstance(line, str):
        raise TypeError("line must be text")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if any(sep in line for sep in _LINE_SEPARATORS):
        raise ValueError("line must be a single line")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("line must not contain control characters")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    try:
        encoded = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"line must be valid UTF-8 text: {exc}") from exc
    return encoded


def main():
    try:
        encoded_line = validate_line(LINE)
    except (TypeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(encoded_line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
