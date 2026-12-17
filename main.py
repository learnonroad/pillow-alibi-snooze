"""Entry for make.fun bounty: The Pillow's Alibi: One Funny Line.

Writes one funny line in English, up to 160 characters, spoken by a pillow
defending itself for making its owner late, to entry.txt in the output
directory.
"""

import os
from pathlib import Path

COURTROOM_PLEA = "Your Honor, I merely held his head; "
ACCOMPLICE_BLAME = "the snooze button, that known accomplice, did all the talking."

PARTS = (COURTROOM_PLEA, ACCOMPLICE_BLAME)


def build_entry_text() -> str:
    """Assemble the pillow's alibi from plea and blame."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
