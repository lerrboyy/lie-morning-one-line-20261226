#!/usr/bin/env python3
"""Write the one-sentence morning-lie entry to entry.txt.

Deterministic, standard library only. The output directory defaults to
/output and can be overridden with the OUTPUT_DIR environment variable
for local testing. Only the contents of the output directory are
cleared; the directory itself is never removed (it may be a mount).
"""

import os
import shutil
from pathlib import Path

LINE = (
    "I lay out clean clothes like a person with a plan, then every "
    "morning I pull yesterday's hoodie off the chair and promise the "
    "plan starts tomorrow."
)


MAX_CHARS = 240
REQUIRED_ELEMENTS = ("morning", "hoodie", "chair", "tomorrow")


def validate(line: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    # One sentence: exactly one sentence-ending mark, at the very end.
    enders = [c for c in line if c in ".!?"]
    if enders != ["."] or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    lowered = line.lower()
    missing = [word for word in REQUIRED_ELEMENTS if word not in lowered]
    if missing:
        raise ValueError(f"entry is missing required elements: {missing}")


def clear_contents(directory: Path) -> None:
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clear_contents(output_dir)
    entry = output_dir / "entry.txt"
    expected = (LINE + "\n").encode("utf-8")
    entry.write_bytes(expected)
    os.chmod(entry, 0o644)
    # Read back and require byte-identical output before succeeding.
    if entry.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back does not match expected bytes")


if __name__ == "__main__":
    main()
