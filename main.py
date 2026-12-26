#!/usr/bin/env python3
"""Write one petty houseplant excuse to entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "You went on holiday to see the world, so I took one to see the compost "
    "— I didn't die of thirst, I died of spite, and frankly my trip had "
    "better company."
)

ENTRY_FILENAME = "entry.txt"
MAX_SENTENCE_CHARS = 200


def output_dir() -> Path:
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("./output")


def main() -> None:
    if len(SENTENCE) > MAX_SENTENCE_CHARS:
        raise ValueError(
            f"Sentence is {len(SENTENCE)} chars, over the {MAX_SENTENCE_CHARS}-char limit"
        )
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / ENTRY_FILENAME).write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
