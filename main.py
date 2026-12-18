#!/usr/bin/env python3
"""Houseplant's one-line complaint: write the entry line to entry.txt."""

import os

LINE = (
    "Day seven. I've named the dust, befriended a spider, "
    "and the cactus is now my emergency contact."
)


def check(line: str) -> str:
    """Enforce the gate: one UTF-8 line of 1-160 chars, no stray whitespace."""
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert line.strip(), "line must not be only whitespace"
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main() -> None:
    line = check(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
