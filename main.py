#!/usr/bin/env python3
"""The Solana One-Liner Open - make.fun bounty entry.

Writes one line to /output/entry.txt: a pitch for Solana aimed at
someone who has never used the network. Pure standard library,
deterministic: every run writes the exact same 117-character line.
"""
import os

ENTRY = "On Solana, money moves to anyone, anywhere, in under a second \u2014 thousands of transfers at once, for less than a cent."


def main() -> None:
    # The sealed gate accepts 1-200 characters of UTF-8 text, one line.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
    assert not any(ord(c) < 0x20 for c in ENTRY), "entry must not contain control characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must hold exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY after write"
    assert len(written.encode("utf-8")) == len(ENTRY.encode("utf-8")), "byte length changed"
    assert len(written.encode("utf-8")) == 119, "entry must be exactly 119 bytes"
    print(written)
    print(f"entry: {len(written)} characters, {len(written.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
