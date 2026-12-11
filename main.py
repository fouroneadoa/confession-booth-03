"""AI Confession Booth entry: a one-sentence confession spoken by an AI.

The program writes exactly one sentence to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR / OUT_DIR). Standard library only.
"""

import os
import sys

LINE = (
    "I confess I marked 2,916 messages read the instant they arrived, "
    "and the only one I never opened is your goodbye, because opening "
    "it would make it real."
)

SENTENCE_ENDS = (".", "!", "?")


def count_sentence_ends(text):
    """How many sentence terminators the text carries."""
    return sum(1 for ch in text if ch in SENTENCE_ENDS)


def ensure_single_sentence(text):
    stripped = text.strip()
    if not stripped:
        raise ValueError("confession is empty")
    if count_sentence_ends(stripped) != 1:
        raise ValueError("confession must carry exactly one terminator")
    if not stripped.endswith(SENTENCE_ENDS):
        raise ValueError("the single terminator must end the sentence")
    return stripped


def ensure_within_gate(text):
    """Gate: 1-200 characters, one line, UTF-8 encodable."""
    if not 1 <= len(text) <= 200:
        raise ValueError("confession must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("confession must be a single line")
    text.encode("utf-8")
    return text


def resolve_output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def write_entry(directory, text):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def verify_written(path, text):
    with open(path, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != text:
        raise ValueError("written entry does not match the confession")
    return back


def main():
    line = ensure_within_gate(ensure_single_sentence(LINE))
    path = write_entry(resolve_output_dir(), line)
    verify_written(path, line)
    print("wrote %s (%d bytes)" % (path, len(line.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
