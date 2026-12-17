#!/usr/bin/env python3
"""Write one umbrella-voiced excuse (max 280 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I didn't vanish — I eloped with the wind; it swept me off my feet, "
    "while you only ever held me when you were wet."
)


def validate(text: str) -> str:
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(cleaned)}")
    if any(mark in cleaned for mark in ("\n", "\r")):
        raise ValueError("entry must be a single line")
    return cleaned


def write_entry(text: str) -> Path:
    out_dir = Path(os.getenv("OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_bytes(text.encode("utf-8"))
    os.chmod(out_file, 0o644)
    return out_file


def main() -> None:
    line = validate(ENTRY)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
