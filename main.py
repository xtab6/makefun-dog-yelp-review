#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes one dog-written Yelp review of the vet to /output/entry.txt.

The review is a fixed string: the program is deterministic, makes no
network calls and writes exactly one file. It self-verifies the sealed
gate on every run (UTF-8 text, 1 to 200 characters, not only whitespace)
and exits non-zero if the gate ever fails.
"""

import os
import sys

REVIEW = (
    "The vet smelled like fear and other dogs' butts, "
    "poked me with something cold, then gave me a treat "
    "\u2014 five stars, would get poked again."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)

    # Self-verify the sealed gate on every run.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            f"entry.txt is {len(text)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry.txt is only whitespace", file=sys.stderr)
        return 1
    if text != REVIEW:
        print("entry.txt differs from the review it should hold", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
