#!/usr/bin/env python3
"""One product review of being human, written to entry.txt.

The review is a single sentence of at most 25 words that closes
with a star rating, as the bounty asks. It reads like a spec
sheet gone wrong: five senses up front, then the two defects
every owner recognises -- no mute button for the thoughts that
arrive at 3am, and knees that sound like bubble wrap. The last
image is the punchline, and the two-star rating lands as the
verdict on the whole product.
"""

import os
import sys

REVIEW = (
    "Being human: five senses, no mute button for 3am thoughts, "
    "and knees that sound like bubble wrap. ★★☆☆☆"
)

MAX_CHARS = 180  # the gate: 1 to 180 characters of UTF-8 text
MAX_WORDS = 25   # the brief: a single sentence, 25 words or fewer


def check(review):
    """Refuse to ship a review that breaks the brief or the gate."""
    if not 1 <= len(review) <= MAX_CHARS:
        raise ValueError("review must be 1-%d characters" % MAX_CHARS)
    if review != review.strip() or "\n" in review:
        raise ValueError("review must be one line, unpadded")
    if len(review.split()) > MAX_WORDS:
        raise ValueError("review must be %d words or fewer" % MAX_WORDS)
    if not review.endswith(("★", "☆")):
        raise ValueError("review must close with its star rating")
    # One sentence only: the full stop before the stars is the
    # single terminator, so no abbreviations smuggle in a second.
    body = review.rsplit(" ", 1)[0]
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("review must be a single sentence")
    return review


def output_dir():
    """Where the harness wants entry.txt; /output by default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    review = check(REVIEW)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(review)
    return 0


if __name__ == "__main__":
    sys.exit(main())
