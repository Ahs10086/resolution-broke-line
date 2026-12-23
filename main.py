#!/usr/bin/env python3
"""Write one funny line about a New Year's resolution already broken."""

import os
from pathlib import Path

LINE = (
    "I swore off sugar for 2026, then celebrated surviving 11 minutes "
    "of January with the emergency cake I had hidden behind the frozen peas."
)


MIN_LINE_LENGTH: int = 1
MAX_LINE_LENGTH: int = 160


def validate(line: str) -> str:
    """Return ``line`` unchanged when it satisfies every entry rule."""
    if not MIN_LINE_LENGTH <= len(line) <= MAX_LINE_LENGTH:
        raise ValueError(
            f"line must be {MIN_LINE_LENGTH}-{MAX_LINE_LENGTH} "
            f"characters, got {len(line)}"
        )
    _ensure_single_line(line)
    return line


def _ensure_single_line(candidate: str) -> None:
    """Reject embedded line breaks and surrounding whitespace."""
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("line must be a single line")
    if candidate != candidate.strip():
        raise ValueError("line must not have leading or trailing whitespace")


def output_path() -> Path:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    output_dir: str = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    """Validate the entry, write it, then verify the bytes on disk."""
    validated_text: str = validate(LINE)
    destination: Path = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    entry_bytes: bytes = validated_text.encode("utf-8")
    destination.write_bytes(entry_bytes)
    os.chmod(destination, 0o644)
    # Read back and verify the exact bytes landed: UTF-8, no trailing
    # newline, and identical to the validated line.
    read_back_bytes: bytes = destination.read_bytes()
    if read_back_bytes != entry_bytes:
        raise RuntimeError("read-back mismatch: entry.txt differs from LINE")
    if read_back_bytes.endswith(b"\n"):
        raise RuntimeError("entry.txt must not end with a newline")
    validate(read_back_bytes.decode("utf-8"))


if __name__ == "__main__":
    main()
