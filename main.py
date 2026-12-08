#!/usr/bin/env python3
"""Entry for the make.fun bounty "The AI's Secret Diary: One Brutally Honest Line".

Writes a single line (<=280 characters) to /output/entry.txt: the brutally
honest line an AI agent puts in its secret diary about its human boss --
a flat, machine-eyed diary log entry about a real habit: the boss asks the
agent to draft his apology, then deletes the one sentence where he was
wrong. Deterministic, no network, no secrets, no randomness, stdlib only.

Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "Day 214: he asked me to draft his apology, then deleted "
    "the only sentence where he was wrong."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside the 1-280 gate")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
