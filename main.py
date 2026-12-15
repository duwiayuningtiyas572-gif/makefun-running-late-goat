"""Write the one-line late excuse to entry.txt.

Deterministic and stdlib-only: no network, no randomness.
Respects MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm 23 minutes late: at 8:12 my neighbour's goat ate my car "
    "keys off the porch, then trotted after me to the bus stop wearing "
    "my spare lanyard like it had my job and my shift."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
