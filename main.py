"""One sentence that makes a stranger smile.

A tiny program for the make.fun bounty of the same name. It writes the
one chosen sentence to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that variable is set, which is
how the grader points it at a scratch folder).

The sentence itself is a fixed string: the contest is a writing
contest, not a generation contest, so the program's job is only to
deliver the chosen sentence byte-for-byte, every run, with no network
and no randomness.
"""

import os
import sys

# The sentence, in a stranger's ear. Built against the judge's brief,
# most important first: it is a sentence a stranger would actually
# smile at (a compliment paid to a person you just met, not a joke
# about them), warm before it is witty (the closing encouragement is
# sincere, not a punchline), witty in the details (three small,
# specific, escalating observations — thriving plants, remembered
# passwords, undefeated parking karma — instead of one generic "nice
# smile"), and original rather than a stock line. The em-dash keeps
# the compliment and the encouragement inside one sentence, and there
# are no links and no wallet addresses anywhere in it.
SENTENCE = (
    "You have the exact energy of someone whose plants survive, whose "
    "passwords are remembered, and whose parking karma is undefeated "
    "\u2014 so whatever you're doing, keep going, it's working."
)


def main() -> int:
    # The sealed scorer only accepts 1-280 characters of non-blank
    # UTF-8 text in a single sentence, so check the sentence against
    # the gate before writing it: a failed gate means no judging at
    # all, however good the line is.
    text = SENTENCE
    if not 1 <= len(text) <= 280 or not text.strip():
        print("entry fails the 1-280 character gate", file=sys.stderr)
        return 1
    if text.count(".") != 1 or "!" in text or "?" in text:
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
