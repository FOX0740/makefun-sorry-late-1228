#!/usr/bin/env python3
"""Sorry I'm Late: the one-line excuse contest."""
import os
from pathlib import Path

ENTRY = (
    "Sorry for the late reply — I read this, composed a perfect answer in "
    "the shower, then spent three days trying to remember it."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out_path, 0o644)
    # Read-back verification.
    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY + "\n"
    assert written.strip() == ENTRY
    assert len(written.strip()) <= LIMIT
    assert written.count("\n") == 1
    print(ENTRY)


if __name__ == "__main__":
    main()
