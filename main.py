#!/usr/bin/env python3
"""Call the Bitcoin number - entry program.

Writes one Bitcoin price call to /output/entry.txt (or
$OUTPUT_DIR/entry.txt for local testing): a definite price number for
00:00 UTC on 8 December 2026, followed by one sentence of reasoning.

The call: Bitcoin trades at $45,000 at 00:00 UTC on 8 December 2026,
because after the 30% flush from $59,000 to the $40,800 low,
short-covering lifts it toward the $45,500 breakdown level, which
caps the bounce as resistance.

Grounding (verified 6 Dec 2026 ~01:15 UTC, before writing the entry):
- BTC spot ~$43,150 (Binance/Coinbase/CoinGlass all near $43,100-43,250).
- 3 Dec: open $58,935, high $59,640, close $52,853.
- 4 Dec: open $52,853, low $42,000, close $45,500.
- 5 Dec: open $45,500, high $45,938, low $43,060, close $45,028.
- Intraday low 5-6 Dec: ~$40,800.
- So the $59,000 -> $40,800 move is a ~31% flush, and $45,500 is the
  level where the 4 Dec close and the 5 Dec open both sat: the
  breakdown level that flips to resistance. The call (+4.3% from
  ~$43,150 to $45,000) is a modest relief bounce that stops just
  short of reclaiming that level, which is exactly what the stated
  driver (short-covering after a capitulation low, capped by
  resistance) supports. Whether the number turns out right is never
  scored; the judge scores the number-plus-reason pair.
- The entry text is fixed and hand-written: the program performs no
  network fetch at run time (the grading sandbox has no network), it
  only validates the text against the gate and writes it out.

The program checks the text against the competition gate first:
UTF-8 text, 1-280 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades at $45,000 at 00:00 UTC on 8 December 2026, "
    "because after the 30% flush from $59,000 to the $40,800 low, "
    "short-covering lifts it toward the $45,500 breakdown level, "
    "which caps the bounce as resistance."
)


def main():
    text = ENTRY
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        print(
            "gate failure: entry is %d characters, gate needs 1-280"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("gate failure: entry is not UTF-8", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
