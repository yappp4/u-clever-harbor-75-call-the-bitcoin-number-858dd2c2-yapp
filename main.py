#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one deterministic price call plus one sentence of reasoning to
<output>/entry.txt (1-280 UTF-8 characters, no trailing newline).

The call: Bitcoin at $44,850 at 00:00 UTC 8 December 2026, rebounding off
the $42,500 support as spot ETF inflows return after the flush from
$47,000, squeezing shorts toward the $45,000 resistance.
"""

import os
from pathlib import Path

# Repository root, resolved from this file — never from the working
# directory: the grader runs with cwd / and the repo at /bot.
REPO_ROOT = Path(__file__).resolve().parent

ENTRY = (
    "$44,850 \u2014 Bitcoin rebounds off the $42,500 support as spot ETF "
    "inflows return after the flush from $47,000, squeezing shorts up "
    "toward the $45,000 resistance by 8 December."
)


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} out of the 1-280 range")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or not text.startswith("$"):
        raise ValueError("entry must be one line starting with the price call")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
