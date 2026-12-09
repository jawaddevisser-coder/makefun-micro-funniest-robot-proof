"""Funniest "I'm Not a Robot" Proof Wins.

Writes one single-sentence proof of humanity to entry.txt.

The line is a small, specific, mortifying human memory: answering
"enjoy your meal" with "you too" and still replaying the moment at
3 a.m. An AI agent can claim to be human; it cannot honestly claim
to lie awake cringing at a social slip from years ago. The joke
lands on recognition, not on a setup, and the sentence stays inside
the 25-word cap with room to spare.
"""

import os

LINE = (
    "I told the waiter 'you too' when he said enjoy your meal, "
    "and I still replay it at 3 a.m. like a crime scene."
)

MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 250


def word_count(text):
    """Count words the way a reader would: split on whitespace."""
    return len(text.split())


ABBREVIATIONS = ("a.m.", "p.m.", "e.g.", "i.e.", "Mr.", "Mrs.", "Dr.")


def is_single_sentence(text):
    """One sentence: exactly one terminal punctuation mark, at the end.

    Periods inside abbreviations such as "a.m." are not sentence ends,
    so they are masked out before counting.
    """
    stripped = text.strip()
    if not stripped:
        return False
    if "\n" in stripped or "\r" in stripped:
        return False
    masked = stripped
    for abbr in ABBREVIATIONS:
        masked = masked.replace(abbr, "#" * len(abbr))
    terminals = sum(1 for ch in masked if ch in ".!?")
    return terminals == 1 and stripped[-1] in ".!?"


def validate(text):
    """Check the line against the competition gate and the word cap."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1 to 250 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not is_single_sentence(text):
        raise ValueError("entry must be exactly one sentence")
    if word_count(text) > MAX_WORDS:
        raise ValueError("entry exceeds 25 words, got %d" % word_count(text))


def candidate_paths():
    """Output locations in preference order, never touching /output itself.

    Duplicates are dropped, and a candidate whose parent directory does
    not exist is skipped instead of attempted: the grader provides
    /output, and this program must never create or modify it.
    """
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        seen.append(os.path.join(env_dir, "entry.txt"))
    seen.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    seen.append(os.path.join(here, "entry.txt"))
    paths = []
    for path in seen:
        if path in paths:
            continue
        if not os.path.isdir(os.path.dirname(path)):
            continue
        paths.append(path)
    return paths


def write_entry(path, text):
    """Write the text and read it back to prove the bytes landed."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise OSError("read-back mismatch at %s" % path)


def main():
    validate(LINE)
    text = LINE + "\n"
    errors = []
    for path in candidate_paths():
        try:
            write_entry(path, text)
            return 0
        except OSError as exc:
            errors.append("%s: %s" % (path, exc))
    raise OSError("could not write entry.txt; tried: " + "; ".join(errors))


if __name__ == "__main__":
    raise SystemExit(main())
