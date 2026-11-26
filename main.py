"""The Funniest Honest Appliance Error — entry program.

Writes one line to /output/entry.txt: the funniest honest error message
an appliance could show. The text is a fixed constant; the program takes
no input, makes no network call and uses only the standard library, so
every run produces byte-identical output.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The gate is checked here, in main(),
BEFORE anything is written: an invalid text exits non-zero and writes
no file at all.
"""

import sys
from pathlib import Path

#: Hard cap from the rules: at most 200 characters.
MAX_CHARS = 200

#: The entry itself. A fridge reporting its own failure in a flat,
#: put-upon voice: the light works, the cold does not, and with its one
#: job gone it is only an expensive cupboard with a light in it.
ENTRY_TEXT = (
    "ERROR: The light still works. The cold does not. "
    "I am now just a very expensive cupboard with a light in it."
)

#: Where the grader expects the text.
DEFAULT_OUTPUT = "/output/entry.txt"


def entry_problem(text):
    """Return None when *text* may be shipped, else a plain reason why not.

    Checks the official gate first (1..200 characters, not only white
    space), then this entry's stricter design choices: plain ASCII so the
    character count, the byte count and the Node scorer's String.length
    all agree; exactly one line; no control characters.
    """
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < 1:
        return "entry is empty (gate needs 1 to 200 characters)"
    if len(text) > MAX_CHARS:
        return (
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if not text.strip():
        return "entry is only white space"
    if not text.isascii():
        return "entry must be plain ASCII"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        return "entry contains a control character"
    return None


def main(output_path=DEFAULT_OUTPUT):
    """Validate the gate, then write the entry. Returns an exit code.

    The gate check runs first: a failing text prints the reason to
    stderr, returns 1, and no file is created or touched. Only a valid
    text reaches the write, which creates the output directory when it
    is missing and stores the text with no trailing newline, so the
    file's character count is exactly the text's character count.
    """
    problem = entry_problem(ENTRY_TEXT)
    if problem is not None:
        print(f"refusing to write invalid entry: {problem}", file=sys.stderr)
        return 1
    target = Path(output_path)
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(ENTRY_TEXT.encode("utf-8"))
    except OSError as exc:
        print(f"could not write {output_path}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

