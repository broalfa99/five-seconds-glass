#!/usr/bin/env python3
"""Five Seconds to Explain the Glass — make.fun one-line entry.

Writes one sentence, at most 200 characters, the excuse a house cat
gives in the five seconds after knocking a glass off the table,
to /output/entry.txt.

The line (98 characters, verified by running main.py):
    That glass spent all morning hogging my sunbeam, so I relocated it to the floor, where it belongs.
"""

import os
import sys

LINE = "That glass spent all morning hogging my sunbeam, so I relocated it to the floor, where it belongs."


def main() -> int:
    # Competition gate, checked here before writing: 1-200 characters,
    # a single sentence, not only whitespace, UTF-8.
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        print(f"gate fail: {len(text)} characters, need 1-200", file=sys.stderr)
        return 1
    if "\n" in text or not text.strip():
        print("gate fail: must be one non-blank line", file=sys.stderr)
        return 1
    # The brief wants exactly one sentence: one terminal punctuation mark.
    if sum(text.count(c) for c in ".!?") != 1:
        print("gate fail: must be exactly one sentence", file=sys.stderr)
        return 1
    # Optional output path, so the entry can be tested locally without
    # root-owned /output: `python3 main.py /tmp/entry.txt`.
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and re-verify the exact bytes on disk.
    written = open(out_path, encoding="utf-8").read()
    assert written == text, "round-trip mismatch"
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
