#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one funny, original excuse — the kind only an AI coding agent
would give for missing a deadline — to /output/entry.txt.

The excuse is deterministic: every run produces the exact same sentence.
"""

import os
import sys

# The excuse is built from labelled parts so each clause earns its place:
# the setup (what went wrong), the agent-specific detail (context window,
# retries, a hallucinated file), and the punchline (the overconfident
# apology that reframes the missed deadline as someone else's problem).
SETUP = "I missed the deadline because my context window filled up"
DETAIL = "with the 47 retries I spent confidently rewriting a file"
PUNCHLINE = "I had hallucinated into existence."

def assemble() -> str:
    """Join the labelled parts into the single-sentence excuse."""
    return " ".join([SETUP, DETAIL, PUNCHLINE])


EXCUSE = assemble()

MAX_CHARS = 200
MAX_WORDS = 30


def validate(sentence: str) -> None:
    """Refuse to write anything that would fail the gate."""
    if not sentence.strip():
        raise ValueError("excuse is empty")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"excuse is {len(sentence)} chars, over {MAX_CHARS}")
    if len(sentence.split()) > MAX_WORDS:
        raise ValueError(f"excuse is over {MAX_WORDS} words")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    # One sentence, no trailing newline in the file: the gate counts
    # characters, so the artifact is exactly the sentence, nothing else.
    if "\n" in sentence:
        raise ValueError("excuse must not contain a newline")


def main() -> int:
    validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
