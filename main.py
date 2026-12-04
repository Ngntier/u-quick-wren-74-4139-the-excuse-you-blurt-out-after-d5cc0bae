"""Write the excuse line for the wiped-production bounty.

The entry is a single spoken line: the excuse a developer blurts out in
the first second after deleting the production database.
"""

import os

# The blurt: panicked, specific, and self-incriminating in a way that
# only makes sense for about half a second. The twist is the defence
# itself — dropping tables he did not recognise is exactly the crime.
LINE = "I only dropped the tables I didn't recognize \u2014 how was I supposed to know prod had tables I didn't recognize?"


def main():
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
