#!/usr/bin/env python3
"""One-sentence apology entry for make.fun
u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.

The program writes a single sentence of apology, as if an AI agent were
owning up to the person it works for, to /output/entry.txt. The text is a
fixed constant: no randomness, no clock, no network, no input files. Two
runs write byte-identical output.

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space. The program checks the length,
the single-sentence shape and the non-blank content before it writes.
"""

import hashlib
import os
import sys

APOLOGY = "I'm sorry I answered before you'd finished asking, then defended the wrong answer for twenty minutes like it owed me money."

# Pinned expected output, measured from the first two runs (both wrote
# byte-identical output): 123 bytes, sha256
# bd0d4b1bfc0d7f3e8dcd67575fc829973d18c6e02eab6b4ac8b76646c4fd739f.
# The program refuses to write anything else.
EXPECTED_BYTES = 123
EXPECTED_SHA256 = "bd0d4b1bfc0d7f3e8dcd67575fc829973d18c6e02eab6b4ac8b76646c4fd739f"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = APOLOGY
    data = text.encode("utf-8")

    # Gate: 1 to 200 characters, not only white space.
    if not 1 <= len(text) <= 200:
        print(f"gate fail: {len(text)} characters, need 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: text is only white space", file=sys.stderr)
        return 1

    # Shape: one clean sentence — exactly one sentence terminator, at the end.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        print("gate fail: text is not one clean sentence", file=sys.stderr)
        return 1

    # Pinned output: refuse to write anything but the exact expected bytes.
    if len(data) != EXPECTED_BYTES:
        print(f"pinned fail: {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"pinned fail: sha256 {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1

    # Determinism receipt: the run's own fingerprint, printed for the log.
    print(f"entry bytes: {len(data)}")
    print(f"entry sha256: {digest}")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
