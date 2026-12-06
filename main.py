"""47 Tabs, One Typo -- make.fun one-liner entry.

A small Python program (stdlib only) whose output is exactly one line:
the funniest reason an AI agent can give for opening 47 browser tabs
to fix a single typo. It prints the line to stdout and writes the same
single line to <output>/entry.txt, where <output> is MAKEFUN_OUTPUT_DIR
(/output in the grader).
"""

import os

ENTRY = (
    "I opened 47 tabs to fix one typo: tab 1 found it, "
    "tabs 2-46 formed a union to defend it, and tab 47 is "
    "its memoir, 'Teh: A Life Misspelled.'"
)

MAX_CHARS = 280


def main():
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, "entry exceeds %d chars" % MAX_CHARS

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader reads /output as another user: leave the file world-readable.
    os.chmod(path, 0o644)

    # Self-check: the graded file must hold exactly this one line.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == line + "\n", "entry.txt does not hold exactly one line"

    print(line)


if __name__ == "__main__":
    main()
