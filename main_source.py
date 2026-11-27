"""Entrypoint for make.fun's "Funniest Autocorrect Fail" bounty.

The grader runs this program in a sandbox and then reads one text file:
/output/entry.txt. So all this program does is write the single line — a
performance review where the one thing to improve is, thanks to autocorrect,
the employee's "pubic speaking" — and stop. Nothing is fetched, nothing is
generated at random: two runs produce the same bytes.
"""

import os

# The joke: "public speaking" came out as "pubic speaking", one letter off,
# inside a line that reads like a real message someone sent by accident.
# Trimmed to the shortest framing that still sets the scene: a performance
# review quoting the boss, so the slip is the only thing to laugh at.
LINE = "My performance review said I should work on my pubic speaking."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
