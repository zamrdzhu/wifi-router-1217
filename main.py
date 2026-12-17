#!/usr/bin/env python3
"""Write the one-line Wi-Fi router confession to /output/entry.txt.

Deterministic, standard library only, no network access. The output
directory can be overridden with MAKEFUN_OUTPUT_DIR for local testing;
the grader's default is /output.
"""

import os

# The router's confession: it reframes the nightly crash as a nightly
# resignation, then names the three jobs it never signed up for. Deadpan,
# specific, and well under the competition's 280-character gate.
LINE = (
    "Confession: I don't crash at midnight, I resign nightly — I'm a $29 "
    "router being asked to stream 4K, host your Zoom, and raise your "
    "smart fridge, and I need boundaries."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
