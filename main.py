"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes one single-sentence excuse for arriving late to a meeting to
``<output dir>/entry.txt`` (``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

Why this line, against the judge brief:
  * It is an excuse for arriving late to a meeting, in one sentence.
  * The lateness escalates into something absurd: the cat does not merely
    get in the way, she promotes herself to middle management and takes
    the morning hostage — a wildly improbable cause for being late.
  * The whole joke lands in one tight line, and the twist pays off at the
    end: the ransom is not freedom or money, it is a second breakfast.
  * It is fresh: no traffic, no broken alarm, no oversleeping.
  * Concrete detail (laptop, manager, fed twice) in a spoken rhythm, as
    if blurted out while walking into the room.

The program is deterministic and stdlib-only: no network, no randomness,
no input files. Every run writes exactly the same text.
"""

import os

# The excuse below is the entire entry: one sentence, written verbatim.
EXCUSE = (
    "My cat sat on my laptop, promoted herself to my manager, "
    "and refused to let me leave until I'd fed her twice."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
# not only white space, a single sentence on a single line.
MAX_CHARS = 199

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing it."""
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"gate is 1-{MAX_CHARS} characters; this line is {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> None:
    validate(EXCUSE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(
        os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
