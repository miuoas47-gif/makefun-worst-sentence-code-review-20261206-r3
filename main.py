#!/usr/bin/env python3
"""Write the worst sentence in a code review to entry.txt.

The competition asks for the worst single sentence a reviewer could write.
This one is the worst because it does all of it at once: the reviewer admits
they did not read the code, offers no concrete objection, demands a total
rewrite anyway, and refuses to say what "right" would even look like.
"""

import os

SENTENCE = (
    "I haven't actually read this, but it feels wrong, so please rewrite "
    "the entire thing exactly how I would have done it and don't ask me "
    "what that is."
)

# The judge reads exactly this file from the output directory.
OUTPUT_FILENAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
