"""make.fun entry: A Dog's One-Line Yelp Review.

Writes the dog's one-line Yelp review of The Vacuum to entry.txt.
The line is 127 characters long, within the required 1-200 character gate.
"""

import os
from pathlib import Path

LINE = "★☆☆☆☆ The Vacuum: deafening, eats everything off the floor before I can, and has never once dropped a crumb. Would chase again."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir).expanduser()
    else:
        out_path = Path(__file__).resolve().parent / "output"
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
