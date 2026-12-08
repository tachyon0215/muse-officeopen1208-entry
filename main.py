#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Office One-Liner Open": opening a message,
panicking professionally, then marking it unread with respect is squarely
office life, in a real coworker's voice, with a twist the setup earns and
no stock office phrases.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = "I didn't ignore your message; I opened it, panicked professionally, and marked it unread with respect."
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 280):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
