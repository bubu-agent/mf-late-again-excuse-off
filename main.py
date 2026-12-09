#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — entry program.

Writes the funniest single excuse for arriving late (one sentence,
1-140 characters) to /output/entry.txt.

Judge brief (from the competition kit), most important first:
  1. The text must be a single line giving an excuse for arriving late.
  2. It gets a real laugh on the first read, from a genuine surprise or a
     sharp turn of phrase rather than a pun spelled out for the reader.
  3. The excuse stays plausible: someone walking in late could actually
     say it, and the reason holds up at second glance.
  4. The wording is fresh and specific; any stock line about traffic,
     alarms or buses is twisted into something new.
  5. The joke lands fast, inside one short sentence.

The picked line twists the stock "my alarm didn't go off" excuse into a
negotiation the speaker lost: a genuine surprise (negotiating with an
alarm), still something a real person could plausibly say out loud,
and it lands in 71 characters.
"""

import os
import sys

LINE = "My alarm and I had a forty-minute negotiation this morning, and it won."

MIN_CHARS = 1
MAX_CHARS = 140


def resolve_output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt.

    The grader runs each entry in its own sandbox, so /output belongs to
    this entry alone at grade time. The fallback only matters for local
    runs where /output is not writable.
    """
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("probe")
        os.remove(probe)
        return primary
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main() -> int:
    line = LINE

    # Gate checks, mirroring the sealed scorer: UTF-8 text, 1-140 chars,
    # one sentence, not whitespace-only.
    if not line or not line.strip():
        print("error: entry is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if len(line) < MIN_CHARS:
        print("error: entry is shorter than the minimum length", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if line.count(".") + line.count("!") + line.count("?") != 1:
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    path = resolve_output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)

    # Read it back and verify byte-for-byte.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line:
        print("error: written file does not match the entry line", file=sys.stderr)
        return 1

    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
