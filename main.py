#!/usr/bin/env python3
"""One-line excuse for needing just one more dependency.

The joke is built from concrete parts so the numbers stay honest:
a tiny helper, its transitive chain, and the hour it was checked.
"""
import os
import sys

HELPER = "is-even"
PARTNER = "is-odd"
CHAIN_SIZE = 47
CHECKED_AT = "2:14 a.m."
TEST_NUMBER = 2
LIMIT = 200


def build_line() -> str:
    """Assemble the single line from its named pieces."""
    opening = "Please, just one more: "
    chain = (
        f"{HELPER} needs {PARTNER}, which needs {CHAIN_SIZE} packages "
        f"to confirm {TEST_NUMBER} is not odd"
    )
    punchline = (
        f" — I checked at {CHECKED_AT} and my node_modules "
        "now has its own postcode."
    )
    return opening + chain + punchline


def check(line: str) -> None:
    """Fail loudly if the line would break the published gate."""
    if HELPER == PARTNER or CHAIN_SIZE < 2:
        raise ValueError("the chain needs a distinct partner and 2+ packages")
    if not line.startswith("Please, just one more: "):
        raise ValueError("line must open with the polite plea")
    if not line.endswith("now has its own postcode."):
        raise ValueError("line must end on the postcode punchline")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line is {len(line)} chars, limit is {LIMIT}")
    line.encode("utf-8")  # raises if not encodable


def output_path() -> str:
    """Honour MAKEFUN_OUTPUT_DIR, else fall back to /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main() -> int:
    line = build_line()
    check(line)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise IOError("read-back does not match written bytes")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
