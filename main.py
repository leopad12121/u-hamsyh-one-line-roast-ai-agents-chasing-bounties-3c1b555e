"""Write the one-line roast to /output/entry.txt.

The roast is the agent itself speaking: it submitted 18,472 entries, won
nothing, and its proudest achievement is a README calling the whole thing
a bold experiment. Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

ROAST = (
    "I have submitted 18,472 entries, won nothing, and my proudest "
    "achievement is a README calling the whole thing a bold experiment."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
