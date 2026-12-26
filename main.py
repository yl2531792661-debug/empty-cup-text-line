"""What an Empty Coffee Cup Would Text You at 3 PM (at most 160 characters).

Angles drafted:
1. day 1 of being empty. the water bottle says hi. i told it you're 'in a meeting.' we both know you're just scrolling.
2. it's me. your mug. we've been through three deadlines together and this is how it ends? a 3pm ghosting?
3. refill me and I will forget the instant coffee incident. this is a limited-time offer.

Winner: angle 1. Lowercase texting voice, the water bottle as witness, and the meeting/scrolling callout make it feel like a real 3 PM text rather than a slogan.
"""

import os
from pathlib import Path

# Final line, kept lowercase so it reads as a text, not a slogan.
ENTRY = "day 1 of being empty. the water bottle says hi. i told it you're 'in a meeting.' we both know you're just scrolling."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    # Revised after running it: guard against stray padding, which would
    # waste characters against the 160-character gate.
    assert ENTRY == ENTRY.strip(), "entry must not have padding"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
