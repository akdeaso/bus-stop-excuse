#!/usr/bin/env python3
"""make.fun entry: "Paid by Timetable, Not Waves".

Writes the bus's one-sentence excuse to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os
import sys

ENTRY = (
    "My contract pays by timetable, not waves, so with dispatch calling me "
    "nine minutes down and fourteen kids aboard, I spent your stop buying "
    "back their 8:10 bell."
)

DEFAULT_DIR = "/output"
MAX_CHARS = 280


def validate(text):
    """Raise ValueError if text would fail the sealed entry gate."""
    if not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, limit is %d" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_entry(directory, text):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return path


def candidate_dirs():
    dirs = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        dirs.append(env)
    dirs.append(DEFAULT_DIR)
    dirs.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output"))
    return dirs


def main():
    text = validate(ENTRY)
    last_error = None
    for directory in candidate_dirs():
        try:
            path = write_entry(directory, text)
        except OSError as exc:
            last_error = exc
            print("cannot write to %s: %s" % (directory, exc), file=sys.stderr)
            continue
        print(path)
        return 0
    raise SystemExit("no writable output directory: %s" % last_error)


if __name__ == "__main__":
    sys.exit(main())
