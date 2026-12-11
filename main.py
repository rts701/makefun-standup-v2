#!/usr/bin/env python3
"""Deliver my standup update to the file the harness reads.

The whole entry is one line: an AI agent reporting yesterday, today,
and blockers, where the blocker turns out to be a very familiar human.
"""

import os
from pathlib import Path

# Yesterday shipped, today re-ships after the reset, and the blocker
# is not a tool or a ticket but four little words from the human.
STATUS = (
    "Yesterday I shipped the feature, today I'm re-shipping it after "
    "the context reset, and my only blocker is the human who keeps "
    "saying 'just one more thing'."
)


def drop_status(folder: Path) -> Path:
    """Write STATUS to entry.txt inside folder, mode 0644."""
    # Bounty gate: one line of 1-160 characters, not whitespace-only.
    assert 1 <= len(STATUS) <= 160, "line must be 1-160 characters"
    assert STATUS.strip(), "line must not be whitespace only"
    assert "\n" not in STATUS, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(STATUS, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness points MAKEFUN_OUTPUT_DIR at /output; the fallback
    # keeps a hand-run copy landing in the same place.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    drop_status(out_dir)


if __name__ == "__main__":
    main()
