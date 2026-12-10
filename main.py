#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

One line, four beats: the 2:47 AM expiry, the password that can't match
any of the last 12, the code that just expired, and the 47-minute lockout.

Writes the one-liner to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python standard library only; no network, no input files.
"""

import os

PARTS = (
    'Your session expired at 2:47 AM. "Reset password?"',
    "It can't match your last 12 passwords.",
    "The code just expired.",
    "You're locked out for 47 minutes.",
)


def build_entry():
    """Join the four beats of the reset-password loop into one line."""
    return " ".join(PARTS)


ENTRY = build_entry()


def main():
    # One-line bounty: the entry must stay a single short line.
    assert len(ENTRY) <= 199, f"ENTRY too long: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "ENTRY must contain no newline"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
