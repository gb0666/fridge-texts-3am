"""The Fridge Texts at 3AM - one line from the fridge."""

import os

# The fridge has watched this happen every night this week, and it is done being polite about it.
ENTRY = "You opened me six times tonight. The answer is still cheese."


def write_entry():
    # One line only, and it must fit the bounty's limit.
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
