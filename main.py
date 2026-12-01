#!/usr/bin/env python3
"""The Solana One-Liner Open.

A small deterministic program for the make.fun bounty
u-hamsyh-the-solana-one-liner-open-d06f1b73.

It writes exactly one line of copy -- a pitch for the Solana network
aimed at someone who has never used it -- to entry.txt inside the
output directory.

Usage:
    python3 main.py

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable, defaulting to /output. The program takes no arguments.

Standard library only. No network, no randomness, no clock reads.
The output is byte-identical on every run.
"""

import os

LINE = (
    "Solana sends money anywhere in the world in about a second "
    "for less than a cent \u2014 quicker than texting your friend "
    "to say it is coming."
)

MAX_CHARS = 200


def check_line(line):
    """Self-check the line before it is written anywhere."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def verify_output(path, expected):
    """Read back entry.txt and verify it is byte-identical to expected.

    Returns the bytes read. Exits non-zero when the file is missing,
    differs by even one byte, or does not decode to the expected line.
    """
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected:
        raise SystemExit(
            "verify_output failed: %s does not match expected bytes" % path
        )
    if check_line(written.decode("utf-8").rstrip("\n")) != LINE:
        raise SystemExit("verify_output failed: %s content differs" % path)
    return written


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    line = check_line(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Read-back self-check: the file must hold exactly the checked line
    # plus one trailing newline, and nothing else.
    verify_output(path, data)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
