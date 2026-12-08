#!/usr/bin/env python3
"""Entry for make.fun: Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes one compact, repeatable formula for making AI Shorts to
/output/entry.txt: the hook template for the first two seconds, the
caption system, the retention beat map and the tool chain, applied
beat by beat to the example Short "I Let My AI Farm a Testnet While
I Slept". Stdlib only, deterministic, no randomness: the text is a
constant. The gate requires 1 to 280 characters of UTF-8 text, so
guard the length before writing anything.
"""

import os
import sys

# The formula, compressed to the 280-character gate: hook, captions, beats, tools.
LINE = (
    "HOOK 0-2s: alarm 06:00+balance\u2191; 'My AI farmed while I slept' "
    "\u2014 loop '2am=what?' CAPS: word-by-word Anton Bold white, yellow "
    "$/#, low-3rd. BEATS: 0-2 hook; 2-12: 02:00,03:30,05:00; 12-20 "
    "fail=re-hook; 20-27 balance now; 27-30 Q tomorrow. TOOLS: "
    "CapCut+ElevenLabs, 9:16 1080p30."
)

MAX_CHARS = 280


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # The grader collects /output as another user: leave it world-readable.
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip check: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("error: entry.txt does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
