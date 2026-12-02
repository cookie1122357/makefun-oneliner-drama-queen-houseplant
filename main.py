"""Drama Queen Houseplant — the complaint of a houseplant left dry for nine days.

This program writes the plant's one line to entry.txt so the house judge
can read it. The line itself is fixed; the program only delivers it.
"""

import os

# The plant's line, exactly as written.
ENTRY = "I have been standing here, unwatered, for nine days — nine! — and you watered the PLASTIC cactus."

# Longest line the gate accepts.
LIMIT = 140


def run():
    """Clean the line, check it fits the gate, and write it out."""
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, (
        f"line is {len(line)} characters long, but the gate wants 1 to {LIMIT}"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    run()

# Only entry.txt is judged; the code itself is just the delivery truck.
