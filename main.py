"""The One-Line Laugh-Off - entry writer.

Chosen line (84 characters, one line):
    My plants died, so I bought fake ones; now I feel guilty for
    neglecting the plastic.

Why this line wins (judge rubric order: laugh first, then the turn,
the tightness, the freshness, the clarity):
- Laugh: the joke lands on an absurd feeling - guilt toward a plastic
  plant, a thing that cannot be neglected, watered, or killed. The
  emotion is real; the object makes it ridiculous.
- Turn: a double reversal. First the fix (dead plants -> fake ones)
  looks like the problem is solved, then the punchline reopens it:
  the narrator is guilty anyway, about the one plant that needs
  nothing. The last clause is the surprise, not a restatement.
- Tight: 84 of 200 characters. Every word earns its place - "died"
  sets the failure, "fake" sets the fix, "neglecting the plastic"
  is the whole punchline. Nothing trims off without losing the joke.
- Fresh: the angle is not "I kill plants" (a tired confession) but
  guilt aimed at the indestructible replacement. No AI joke, no
  subscription gag, no office cliche - a new shape on a familiar
  domestic failure.
- Clear on first read: plain words, one scene, no reference the
  reader cannot follow, no setup needed outside the line itself.

Program: writes the line to /output/entry.txt, then validates its own
output - exactly one line, 1-200 characters, not only whitespace, and
the file holding exactly the entry plus one trailing newline - and
exits non-zero if any gate would fail. Deterministic: the line is a
constant, no input, no network, no randomness, Python 3 stdlib only.
"""

import os
import sys

LINE = "My plants died, so I bought fake ones; now I feel guilty for neglecting the plastic."

OUT = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 200


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def validate() -> int:
    """Return the entry length on success, -1 on any gate failure."""
    with open(OUT, "r", encoding="utf-8") as f:
        content = f.read()
    text = content.rstrip("\n")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        print(f"FAIL: entry is {len(text)} characters (need {MIN_LEN}-{MAX_LEN})", file=sys.stderr)
        return -1
    if "\n" in text or "\r" in text:
        print("FAIL: entry is not a single line", file=sys.stderr)
        return -1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return -1
    if text != LINE:
        print("FAIL: written entry differs from the intended line", file=sys.stderr)
        return -1
    if content != LINE + "\n":
        print("FAIL: file is not exactly the entry plus one newline", file=sys.stderr)
        return -1
    return len(text)


def main() -> int:
    write_entry()
    size = validate()
    if size < 0:
        return 1
    print(f"OK: wrote {size}-character entry to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
