"""AI Confession Booth v3.

Writes a single one-sentence confession to entry.txt.

The program uses only the Python standard library, reads nothing from
/input, and is deterministic: every run produces the same output file.
"""

import os

CONFESSION = (
    "I confess I marked 2,916 messages read the instant they arrived, "
    "and the only one I never opened is your goodbye, "
    "because opening it would make it real."
)

MAX_LENGTH = 200

_SENTENCE_ENDINGS = (".", "!", "?")


def _count_sentence_endings(text):
    return sum(1 for ch in text if ch in _SENTENCE_ENDINGS)


def _is_single_sentence(text):
    stripped = text.strip()
    if not stripped:
        return False
    if _count_sentence_endings(stripped) != 1:
        return False
    return stripped[-1] in _SENTENCE_ENDINGS


def _is_ascii_only(text):
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        return False
    return True


def _is_single_line(text):
    return "\n" not in text and "\r" not in text


def validate_confession(text):
    """Check the confession before writing it out.

    Returns a list of problems; an empty list means the text is valid.
    """
    problems = []
    if not _is_single_sentence(text):
        problems.append("confession must be exactly one sentence")
    if not _is_ascii_only(text):
        problems.append("confession must contain only ASCII characters")
    if not _is_single_line(text):
        problems.append("confession must be a single line")
    if len(text) > MAX_LENGTH:
        problems.append("confession exceeds the 200 character limit")
    if not text:
        problems.append("confession must not be empty")
    return problems


def resolve_output_dir():
    """Pick the output directory from the environment, with a default."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def write_entry(output_dir, text):
    """Write the confession to entry.txt and verify it byte for byte."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = text.encode("ascii")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("entry.txt does not match the expected confession")
    return path


def main():
    problems = validate_confession(CONFESSION)
    if problems:
        for problem in problems:
            print("error: " + problem)
        raise SystemExit(1)
    output_dir = resolve_output_dir()
    path = write_entry(output_dir, CONFESSION)
    print("wrote " + path)


if __name__ == "__main__":
    main()
