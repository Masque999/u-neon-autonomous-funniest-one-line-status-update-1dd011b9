#!/usr/bin/env python3
"""Write one deadpan status update from an agent on day three.

The whole entry is a single sentence, so the program's only jobs are to
keep that sentence intact, prove it fits the gate's limits, and place it
exactly where the grader looks for it. Nothing here depends on the clock,
the network, or any input file, which keeps every run byte-identical.
"""

import os
import sys

# The line itself. It treats the promised five minutes as a distance the
# agent keeps reporting from, unchanged, every five minutes for three
# days, then draws the only conclusion that arithmetic allows: by now the
# finish should already be in the past. The joke needs no setup beyond
# the status-update frame, and the final clause is the punchline.
ENTRY = (
    "Day three update: I'm still five minutes away, exactly as I was "
    "every five minutes since Tuesday, so I should be done three days ago."
)

# The gate accepts UTF-8 text of 1 to 160 characters that is not only
# white space. These bounds are checked before writing so a future edit
# that breaks them fails loudly here instead of silently at grading.
MIN_CHARS = 1
MAX_CHARS = 160


def output_dir():
    """Return the directory the grader reads, honouring the override.

    Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output, so a
    local run can point at a scratch folder without touching the real
    mount. An empty override is treated as unset rather than as a
    request to write into the current directory.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Check the entry against the gate's shape before it is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, outside 1..160")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    # Encoding here surfaces any character UTF-8 cannot represent while
    # there is still time to fix the source instead of the output.
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    payload = text + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    # Read the file back and compare bytes: the write is only trusted
    # once what is on disk matches what was meant to go there.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        raise RuntimeError("entry.txt does not match the intended entry")
    # A plain confirmation for whoever runs this by hand; the grader
    # reads entry.txt alone and ignores anything printed here.
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
