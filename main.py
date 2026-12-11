#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — entry program.

Writes one line to /output/entry.txt. The popup admits the timing was
chosen: unsaved deck, 40 tabs, boss on screen-share, for an update
nobody will notice — with the only two buttons such popups ever offer:
restart now, or restart mid-sentence.
"""

import os

LINE = (
    "Restart required: we waited for your unsaved deck, 40 tabs and "
    "boss on screen-share to install an update you'll never notice. "
    "[Restart now] [Restart mid-sentence]"
)

MAX_CHARS = 199


def check(line: str) -> str:
    """Enforce the gate locally: one line, 1-199 characters, not blank."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    # Deterministic: the same honest popup on every run, no network.
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} chars, {len(line.split())} words")


if __name__ == "__main__":
    main()
