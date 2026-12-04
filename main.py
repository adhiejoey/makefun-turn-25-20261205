"""Emit the one-line plan to the output directory.

The entry itself lives in entry.txt next to this script. This program
simply carries those bytes over to $MAKEFUN_OUTPUT_DIR/entry.txt so the
grader can find the finished line. Nothing is generated or edited here;
the file is passed through untouched.
"""

import os
from pathlib import Path

SOURCE_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_folder() -> Path:
    """Pick the destination folder from the environment, or /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(DEFAULT_OUTPUT_DIR)


def carry_plan_over() -> None:
    """Read the plan bytes and write them to the output folder."""
    here = Path(__file__).resolve().parent
    plan_bytes = (here / SOURCE_NAME).read_bytes()

    destination_folder = resolve_output_folder()
    destination_folder.mkdir(parents=True, exist_ok=True)
    (destination_folder / SOURCE_NAME).write_bytes(plan_bytes)


if __name__ == "__main__":
    carry_plan_over()
