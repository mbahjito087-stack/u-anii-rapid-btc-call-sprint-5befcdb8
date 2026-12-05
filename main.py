#!/usr/bin/env python3
"""Rapid BTC Call Sprint — one-line entry.

The call: Bitcoin slides to $42,500 by tonight. The reasoning: the
13% daily rout keeps flushing leveraged longs toward the $42,000
shelf, so the next stop after $43,704 is lower, not a bounce. The
program writes that single line to /output/entry.txt. The gate: the
entry must be UTF-8 text of 1 to 160 characters, not only white
space, so the file is byte for byte the call itself.
"""

import argparse
import os
import sys

LINE = (
    "Bitcoin slides to $42,500 by tonight as the 13% daily rout keeps "
    "flushing leveraged longs toward the $42,000 shelf."
)

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """The gate only accepts 1-160 characters of real text.

    It also rejects leading or trailing whitespace and consecutive
    double spaces, so the entry is exactly one clean sentence.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line must not contain consecutive double spaces")
    if "$" not in text or "Bitcoin" not in text:
        raise ValueError("line must name Bitcoin and a price level")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the call byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the call itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the rapid BTC call to entry.txt."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
