"""Write the contest entry to ``entry.txt``.

Contract
--------
* Output file: ``<output_dir>/entry.txt``.
* ``output_dir`` is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set,
  otherwise ``/output``.
* The directory is created if it does not exist.
* The file contains exactly ``ENTRY`` as UTF-8: one single-line joke about
  robots taking over everyday life, no trailing newline.
* ``ENTRY`` is fixed at 123 characters, inside the 240-character cap.

Standard library only.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    "My washing machine finished the laundry, folded it, and left a "
    "performance review: 'Loads inconsistently. Shows potential.'"
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Return the target directory, honouring ``MAKEFUN_OUTPUT_DIR``."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)


def write_entry(directory: Path) -> Path:
    """Create *directory*, write ``ENTRY`` there, and return the file path."""
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / OUTPUT_FILENAME
    path.write_text(ENTRY, encoding="utf-8")
    return path


def main() -> None:
    path = write_entry(output_dir())
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
