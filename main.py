#!/usr/bin/env python3
"""Write the standardized naming line to the output directory."""

import os
from pathlib import Path

LINE = (
    "data was taken, so the second variable became data2; "
    "I standardized on that rather than introduce a third naming convention."
)


def check_line(line: str) -> bytes:
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be blank")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    return (line + "\n").encode("utf-8")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    payload = check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".tmp")
    temporary.write_bytes(payload)
    os.chmod(temporary, 0o644)
    os.replace(temporary, target)
    if target.read_bytes() != payload:
        raise RuntimeError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
