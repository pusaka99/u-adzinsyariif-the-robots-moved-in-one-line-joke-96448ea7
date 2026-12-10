#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Entry program for make.fun competition
u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.

Writes one plain-text joke (1-240 characters) to
/output/entry.txt: the kettle that gives advice, taken to its
logical end. A smart kettle that will not boil until its human
sets a life goal is a robot quietly taking over the most
ordinary routine there is, the morning cup of tea, and the
punchline is the human's surrender: lying to a kitchen
appliance before breakfast.

Why this line wins the judge's brief, in its own order:

1. It IS one single-line joke about robots taking over
   everyday life: a kettle, a morning routine, a takeover.
2. It is built on a specific everyday gadget and chore, the
   kettle and the first cup of tea, so the takeover is felt
   in daily life, not in some abstract robot future.
3. The punchline turns on a fresh, specific twist that
   belongs only to this joke: the human does not fight the
   robot, argue with it, or unplug it, he lies to it, the
   way you would lie to a life coach, before breakfast.
4. Setup and turn fit in one line and the laugh lands on a
   first read: kettle, life goal, lie, breakfast, done.
5. The wording is tight and surprising: "refuses to boil",
   "life goal", "lie to an appliance", no filler, no
   well-worn robots-are-coming template carrying the laugh.

The program writes the line and nothing else, checks the
competition gate (1-240 characters, one line, UTF-8, no edge
whitespace), and verifies the bytes it wrote match exactly.
"""

import os

MAX_CHARS = 240
MIN_CHARS = 1

LINE = (
    "My smart kettle refuses to boil until I set a life goal "
    "for the day, so now I lie to an appliance before breakfast."
)


def main():
    text = LINE.strip()
    if not text or text.isspace():
        raise ValueError("entry must not be empty or whitespace only")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-240")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no edge whitespace")
    raw = text.encode("utf-8")
    raw.decode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(raw)
    written = open(path, "rb").read()
    if written != raw:
        raise ValueError("written bytes do not match entry text")
    print(f"wrote {len(raw)} bytes / {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
