#!/usr/bin/env python3
"""Write one funny line about a New Year's resolution already broken."""

import os
from pathlib import Path

LINE = (
    "I swore off sugar for 2026, then celebrated surviving 11 minutes "
    "of January with the emergency cake I had hidden behind the frozen peas."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return line


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    text = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = text.encode("utf-8")
    path.write_bytes(payload)
    os.chmod(path, 0o644)
    # Read back and verify the exact bytes landed: UTF-8, no trailing
    # newline, and identical to the validated line.
    written = path.read_bytes()
    if written != payload:
        raise RuntimeError("read-back mismatch: entry.txt differs from LINE")
    if written.endswith(b"\n"):
        raise RuntimeError("entry.txt must not end with a newline")
    validate(written.decode("utf-8"))


if __name__ == "__main__":
    main()
