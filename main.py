#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow plus the single catalyst behind it.

The call is a fixed, researched line: SOL is rebounding off $58.58 after
a $7B -> $3.2B perpetuals deleveraging wiped out the forced sellers, so
the next move is a short squeeze as trapped shorts buy back into thin
overhead supply. The target $67.85 sits below the $70.56 trigger level
and the $72.42 seven-day high: a squeeze target, not a fantasy print.
The catalyst is deliberately structural (the perp wipeout), not the
day's headline quantum news, so the angle is one the rest of the field
is unlikely to share.

Deterministic by design: no clock, no randomness, no network, no input
files. Two runs produce byte-identical output.
"""

import os

# The call (v2, sparring winner): one sentence, exact level, tomorrow,
# one catalyst. "Squeezes" names the mechanism; "trapped shorts" names
# the forced buyers; "thin overhead supply" is how it shows in the price.
# Explicit SOL/USD pair; 131 chars, the shortest of the finalists.
ENTRY = (
    "SOL/USD squeezes to $67.85 tomorrow as the $7B-to-$3.2B perp "
    "wipeout leaves trapped shorts buying back into thin overhead "
    "supply."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
