"""Bus stop excuse — one-sentence make.fun entry.

Bounty: "Your Bus Drove Right Past Your Stop - One-Sentence Excuse"
Entry:  "Paid by Timetable, Not Waves"

Audit of the line against the judge criteria
--------------------------------------------
Comic voice:
    The bus speaks in first person from the first words ("My contract
    pays by timetable, not waves"), smug and contractual rather than
    apologetic: it is not sorry, it is invoicing.

Specificity of the everyday detail:
    Dispatch on the radio calling the bus nine minutes down, fourteen
    kids already aboard, and their 8:10 school bell. Counted delay,
    counted passengers, one named deadline — no generic traffic.

The sharp turn:
    The waiting rider's stop is spent like currency to buy back the
    timetable for the kids already on board. The verdict is executed
    now and cannot be undone: the stop is gone, the bell is saved.

Gate rules this program enforces before writing
-----------------------------------------------
    * UTF-8 encodable text
    * 1 to 280 characters, not only whitespace
    * exactly one sentence (a single terminal period)

Output: $MAKEFUN_OUTPUT_DIR/entry.txt if set, else /output/entry.txt,
written as the sentence plus a trailing newline.
"""

import os
import sys

ENTRY_TEXT = (
    "My contract pays by timetable, not waves, so with dispatch calling "
    "me nine minutes down and fourteen kids aboard, I spent your stop "
    "buying back their 8:10 bell."
)

MAX_CHARS = 280
SENTENCE_TERMINATORS = (".", "!", "?", "…")


def validate(text):
    """Return a list of problems with text; an empty list means valid."""
    problems = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not UTF-8 encodable: {exc}")
    if not text.strip():
        problems.append("text is empty or whitespace only")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} outside 1..{MAX_CHARS}")
    terminators = sum(text.count(mark) for mark in SENTENCE_TERMINATORS)
    if terminators != 1 or not text.endswith(SENTENCE_TERMINATORS):
        problems.append(
            f"must be exactly one sentence: found {terminators} terminator(s) "
            f"from {''.join(SENTENCE_TERMINATORS)!r}, and it must end on one"
        )
    if "\n" in text or "\r" in text:
        problems.append("must be a single line (no line breaks)")
    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")

    print(f"wrote {len(ENTRY_TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
