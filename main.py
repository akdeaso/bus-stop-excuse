"""make.fun entry: Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Writes a single one-sentence excuse, in the bus's own voice, to
/output/entry.txt. Standard library only, no network, deterministic.
"""

import os
import sys

ENTRY = (
    "My contract pays by timetable, not waves, so with dispatch calling me "
    "nine minutes down and fourteen kids aboard, I spent your stop buying "
    "back their 8:10 bell."
)


MAX_CHARS = 280


def validate(text):
    """Mirror the sealed gate: UTF-8, 1..280 chars, not blank, one line."""
    if not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry length %d outside 1..%d" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def candidate_dirs():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        yield env
    yield "/output"
    yield os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    validate(ENTRY)
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(ENTRY + "\n")
        except OSError:
            continue
        print(path)
        return 0
    print("error: no writable output directory", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
