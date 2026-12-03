"""The End Is Nigh: Funniest Doomsday Prediction.

The entry is one line: the day the world ends, and the short funny
reason it ends then. The program writes that line to /output/entry.txt,
the file the grader reads, and prints it too.
"""

import os

PREDICTION = (
    "February 29, 2032 \u2014 leap day finally leaps too far "
    "and takes the whole planet with it."
)

OUTPUT_PATH = "/output/entry.txt"

# The gate the grader seals: /output/entry.txt must hold UTF-8 text of
# 1 to 200 characters, not only white space. Refuse to write a line
# that would fail it, instead of shipping an invalid entry.
MAX_ENTRY_CHARS = 200


def main() -> None:
    line = PREDICTION.strip()
    if not line or len(line) > MAX_ENTRY_CHARS or "\n" in line:
        raise ValueError("prediction fails the one-line, 1-200 char gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
