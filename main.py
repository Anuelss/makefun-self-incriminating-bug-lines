"""Write one self-incriminating bug report subject line to the output file.

The entry is a single funny line, written as the subject line of a
software bug report in which the reporter is obviously at fault.
Pure Python standard library only.
"""

import os
import sys

LINE = (
    "BUG: Your email app copied the whole office when I hit "
    "Reply All to complain about my boss"
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARACTERS = 200


def output_path(argv):
    """Return the output path: an optional argument, else the default."""
    if len(argv) > 1:
        return argv[1]
    return DEFAULT_OUTPUT


def write_entry(path):
    """Write the line to path, creating its folder when needed."""
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def verify_entry(path):
    """Read the file back and check it holds one line within the gate."""
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) != 1:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(lines[0]) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1 to 200 characters")
    return lines[0]


def main(argv):
    path = output_path(argv)
    try:
        write_entry(path)
    except OSError:
        # Local runs may not be able to write to /output; fall back to a
        # folder beside the working directory so the entry still appears.
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        write_entry(fallback)
        path = fallback
    written = verify_entry(path)
    print(path)
    print(len(written))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
