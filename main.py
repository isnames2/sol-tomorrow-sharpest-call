"""SOL Tomorrow: The Sharpest Call Wins.

Writes a single SOL price call for tomorrow (Friday 5 December 2026)
to /output/entry.txt. Pure Python standard library, deterministic:
the entry text is a constant, so repeat runs are byte-identical.
"""

import hashlib
import os
import re
import sys

ENTRY = (
    "SOL ends Friday 5 December at $67.50-$68.50, drifting higher as "
    "dip-buyers hold the $64 support and thin pre-weekend liquidity "
    "favours spot bids over sellers. "
    "The call fails if SOL closes below $64.00, which breaks the range "
    "and opens a slide toward $60."
)

OUTPUT_PATH = "/output/entry.txt"


def count_sentences(text: str) -> int:
    """Count sentences, ignoring periods inside decimals like $67.50."""
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text.strip())
    return len([p for p in parts if p.strip()])


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    if not (1 <= len(text) <= 300):
        raise ValueError(f"entry must be 1-300 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    sentences = count_sentences(text)
    if not (1 <= sentences <= 2):
        raise ValueError(f"entry must be 1-2 sentences, got {sentences}")


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
