#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes one original office-life joke (a single sentence) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

ENTRY = "I'm the office fern, and after outlasting four managers and two CEOs, HR promoted me on Tuesday, so now I sign your timesheets."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate (competition.yaml: 1-199 chars, UTF-8, not only
    # whitespace): read the file back and verify it is exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt content mismatch after write")
    if not 1 <= len(written) <= 199 or not written.strip():
        raise SystemExit("entry.txt fails the 1-199 character gate")


if __name__ == "__main__":
    main()
