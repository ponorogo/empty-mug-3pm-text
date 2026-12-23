#!/usr/bin/env python3
"""Write one text from an empty desk mug at 3 PM begging for a refill."""

import os
from pathlib import Path

ENTRY = (
    "hey. 3pm. Empty since lunch. You lifted me 2:40, 2:47, 2:55, "
    "hoping I'd refill myself. I won't. Kitchen, before lift four humiliates us."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
