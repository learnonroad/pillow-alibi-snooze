"""Entry for make.fun bounty: The Pillow's Alibi: One Funny Line.

Writes one funny line in English, up to 160 characters, spoken by a pillow
defending itself for making its owner late, to entry.txt in the output
directory.
"""

import os
from pathlib import Path

PLEA = "Your Honor, I merely held his head; "
BLAME = "the snooze button, that known accomplice, did all the talking."

ENTRY_TEXT = PLEA + BLAME


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
