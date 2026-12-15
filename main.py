#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today — make.fun entry.

Writes a single-line late excuse (1-200 characters, UTF-8) to entry.txt in
$MAKEFUN_OUTPUT_DIR, falling back to /output. Deterministic: every run
writes byte-identical output, so both harness runs grade the same line.
"""

import os
from pathlib import Path

ENTRY = "Sorry I'm late—I dreamed I'd already arrived, and my brain marked me present."


def validate(entry: str) -> None:
    """Enforce the gate: single line, 1-200 chars, not whitespace-only."""
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    # Round-trip verify: what landed on disk is exactly the entry.
    written = target.read_text(encoding="utf-8").rstrip("\n")
    validate(written)
    if written != ENTRY:
        raise RuntimeError(f"round-trip mismatch: {written!r} != {ENTRY!r}")
    print(ENTRY)


if __name__ == "__main__":
    main()
