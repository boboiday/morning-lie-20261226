#!/usr/bin/env python3
"""Write one small morning self-lie to /output/entry.txt."""

import os
import sys

SENTENCE = (
    "I tell myself five more minutes with the phone face-down on the cold "
    "bathroom tile will somehow count as rest, even though I spend all five "
    "rehearsing how late I already am."
)


def main() -> int:
    if not 1 <= len(SENTENCE) <= 240:
        print(
            "morning-lie guard tripped: this confession must stay between "
            f"1 and 240 characters, but it currently runs to {len(SENTENCE)}",
            file=sys.stderr,
        )
        return 1
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        print(
            "morning-lie guard tripped: exactly one sentence was promised, "
            "so the text must carry a single full stop and end on it",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
