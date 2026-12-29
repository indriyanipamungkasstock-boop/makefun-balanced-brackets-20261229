#!/usr/bin/env python3
"""Balanced brackets checker.

For each line of the input file, write "true" if the line's brackets
( ) [ ] { } are balanced and properly nested, otherwise "false".

Rules followed (see RULES.txt):
  * A line ends at LF and nowhere else. Python's str.splitlines() would
    also split at VT, FF, U+0085, U+2028, U+2029, so the file is handled
    as raw bytes and split only on b"\\n".
  * Only the six bracket bytes count. Every other byte -- quotes,
    backslashes, angle brackets, BOM, NUL, emoji, other scripts -- is
    ignored entirely, wherever it stands.
  * A line is balanced when every opener is closed later on the same
    line by the matching kind, in reverse order of opening. The empty
    line and a line with no bracket at all are balanced.
  * Output is one lowercase word per input line, each followed by LF,
    byte for byte, in input order.

The program reads /input/<id>.in and writes /output/<id>.out, taking
the directories from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when set
(grade-local's --driver process hands them over that way).
"""

import os
import sys

# The six bracket characters, as single bytes.
OPENERS = b"([{"
CLOSERS = b")]}"

# Closer byte -> the opener byte it must match.
MATCH = {0x29: 0x28, 0x5D: 0x5B, 0x7D: 0x7B}

# bytes.translate delete-table: drop every byte except the six brackets,
# so only bracket bytes survive. Built once, runs at C speed.
_KEEP = frozenset(b"()[]{}")
_DELETE = bytes(b for b in range(256) if b not in _KEEP)


def line_is_balanced(brackets):
    """True when a bytes object holding only bracket bytes is balanced.

    A plain list works as the stack: openers are pushed, a closer must
    match the top of the stack, and the stack must be empty at the end.
    No recursion, so nests 10,800 deep are no problem.
    """
    stack = []
    push = stack.append
    pop = stack.pop
    for byte in brackets:
        if byte in OPENERS:
            push(byte)
        elif not stack or stack[-1] != MATCH[byte]:
            return False
        else:
            pop()
    return not stack


def split_lines(data):
    """Split raw file bytes into lines on LF only.

    Every line ends with one LF, the last one too, and no further line
    follows it -- so when the data ends with LF the empty piece after
    that final LF is not a line and is dropped. An empty file has no
    lines; a file of only "\\n" has exactly one (empty) line; a file
    ending in "\\n\\n" has one empty line at the end.
    An empty file has no lines at all, so it yields no output.
    """
    if not data:
        return []
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    return lines


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    entries = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    if len(entries) != 1:
        sys.stderr.write("expected exactly one .in file in %s\n" % input_dir)
        return 1
    name = entries[0]
    case_id = name[:-3]

    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    out = []
    append = out.append
    for line in split_lines(data):
        # Keep only the six bracket bytes (C-speed translate), then
        # check that short byte string with the stack.
        brackets = line.translate(None, _DELETE)
        append(b"true\n" if line_is_balanced(brackets) else b"false\n")

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + ".out"), "wb") as handle:
        handle.write(b"".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
