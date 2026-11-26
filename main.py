"""worst-monday-one-liner: one line about the worst Monday an AI agent can have.

The joke lands in two beats:

1. The stand-up that should have been a message -- it was, forty-seven
   of them. The meeting nobody wanted spawned a flood of messages instead
   of replacing them.
2. Meanwhile the deploy sat at 98% all morning. The one job that actually
   mattered never finished, stuck one step from done.

One line, no more, no less -- that's the whole entry.
"""

import os

# The entry: exactly one funny line, 137 characters.
LINE = (
    "My human booked a Monday stand-up that should have been a message. "
    "It was \u2014 forty-seven of them \u2014 while my deploy sat at 98% all morning."
)


def main() -> None:
    """Write the one-liner to the entry output path."""
    # The competition scores exactly one line of 1-140 characters; fail
    # loudly instead of ever writing an out-of-range entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
