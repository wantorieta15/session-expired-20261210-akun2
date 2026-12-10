#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the reset-password loop one-liner to /output/entry.txt.
Python standard library only; no network, no input files.
"""

import os

ENTRY = (
    'Your session expired at 2:47 AM. "Reset password?" '
    "It can't match your last 12 passwords. "
    "The code just expired. "
    "You're locked out for 47 minutes."
)


def main():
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
