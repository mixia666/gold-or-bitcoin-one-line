"""Write one line on gold vs Bitcoin, one year out, to /output/entry.txt.

One line of 140 characters or fewer: a year from today, will gold or
Bitcoin be the better store of value, and why? Deterministic: the same
line, byte for byte, on every run. No network, no randomness. The line
must be exactly one line: no internal newline, no trailing whitespace.

The pick: Bitcoin. Gold sits ~30% below its January 2026 peak (~$5,477)
at ~$3,795/oz and pays nothing to hold, while Bitcoin just ripped 9% in
a day (to ~$45,800) on ETF flows.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 140

LINE = (
    "Bitcoin \u2014 gold sits 30% below its January peak and pays nothing, "
    "while Bitcoin just ripped 9% in a day on ETF flows; "
    "the faster horse wins.\n"
)


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 140 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    validate_line(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
