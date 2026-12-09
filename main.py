"""Famous Last Words Before Prod Breaks — entry program.

Writes one line to /output/entry.txt: the line an AI coding agent
drops right before it breaks production.
"""

import os

LINE = (
    "I pointed the payment webhook at localhost for one quick test. "
    "One customer paid localhost. Eleven thousand followed."
)


def _validate(line: str) -> bytes:
    """Zero-defect gate check: 1-140 chars, English text, not blank."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no edge whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    payload = line.encode("utf-8")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    return payload


def main() -> None:
    payload = _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
