#!/usr/bin/env python3
"""Write the one-line recipe entry to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Spaghetti, Pecorino Romano, black pepper: toast pepper dry, "
    "whisk cheese with hot pasta water, toss off heat—glossy, silky, "
    "fiery cacio e pepe, pure trattoria."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
