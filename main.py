#!/usr/bin/env python3
"""Entry for make.fun bounty 'Name the Final Boss'.

Prints the final boss name to the entry output location.
Python 3.13 standard library only; no network access.
"""

import os
import sys
from pathlib import Path


BOSS_EPITHET = "THE HOLLOW KING"
BOSS_GIVEN_NAME = "MALACHAR"


def compose_boss_name() -> str:
    """Assemble the full final boss name from its parts."""
    return f"{BOSS_GIVEN_NAME}, {BOSS_EPITHET}"


def resolve_entry_path() -> Path:
    """Resolve where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        candidate = Path(entry_out)
        if candidate.is_dir() or entry_out.endswith(("/", os.sep)):
            return candidate / "entry.txt"
        return candidate

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"

    system_output = Path("/output")
    if system_output.is_dir():
        return system_output / "entry.txt"

    return Path.cwd() / "entry.txt"


def check_name_shape(name: str) -> str:
    """Keep the entry exactly one short, pronounceable line."""
    cleaned = " ".join(name.split())
    if not cleaned or len(cleaned) > 60:
        raise ValueError("boss name must be one short line")
    return cleaned


def main() -> int:
    raw_name = compose_boss_name()
    final_boss_name = check_name_shape(raw_name)
    destination = resolve_entry_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(final_boss_name + "\n", encoding="utf-8")
    sys.stdout.write(final_boss_name + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
