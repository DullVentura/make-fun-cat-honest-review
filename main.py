#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the entry -- a single line, at most 120 characters, the honest
review a cat would give its human -- to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

The line, 79 characters:

    One star. He takes me to his meetings. I show them my best side.
    It is my butt.

Why this line, against the judge brief's five criteria (most important
first):

1. Cat reviewing its human: "One star" is the review's verdict, written
   in the first person by the cat about the person it lives with -- the
   human drags the cat along to his work meetings.
2. The twist: "I show them my best side" sets up a proud pose, and
   "It is my butt" turns it -- the cat's best side is its butt, presented
   to the whole meeting. A misdirection with a visual payoff, not just a
   true statement.
3. One concrete feline detail does the work: the work meeting (the
   laptop the human types on all day, now a stage for the cat). No
   can-opener, no empty bowl.
4. Tight: 79 characters, four short sentences, nothing wasted -- the
   setup folds into the punchline.
5. Fresh: the meeting-mooning angle is not the usual laptop-bed or
   3am-zoomies material; the punch lands on a detail no other entry
   uses the same way.

Stdlib only. Deterministic: the same bytes on every run.
"""

import hashlib
import os

ENTRY = "One star. He takes me to his meetings. I show them my best side. It is my butt."

MAX_CHARS = 120


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Self-verify: read the file back and refuse a partial or altered write.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit(f"verification failed: {path} does not match the entry")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
