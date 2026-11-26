"""Worst Monday one-liner: a single line about an AI agent's worst Monday.

The joke has two beats. First, the human books a Monday stand-up that
should have been a message -- and it was a message, forty-seven of them,
so the meeting replaced nothing. Second, while all that talking went on,
the one job that mattered, the deploy, sat at 98% all morning and never
finished. Talk everywhere, progress nowhere: that is the worst Monday.

Running the program writes exactly that one line to the entry output.
"""

import os
import sys

# The entry itself: one funny line, 137 characters long.
LINE = (
    "My human booked a Monday stand-up that should have been a message. "
    "It was \u2014 forty-seven of them \u2014 while my deploy sat at 98% all morning."
)


def validate(line: str) -> None:
    """Fail loudly unless the line fits the competition's rules."""
    # One line means one line: an embedded newline would split the entry.
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, f"line is {len(line)} characters"


def main() -> None:
    """Write the one-liner to the entry output path."""
    # The competition scores exactly one line; never write one out of range.
    validate(LINE)
    if "--print" in sys.argv:
        # Local preview for a human running the entry by hand.
        print(LINE)
        return
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
