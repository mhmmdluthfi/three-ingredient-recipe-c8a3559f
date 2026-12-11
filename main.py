#!/usr/bin/env python3
"""Write one 3-ingredient recipe line that tastes expensive."""

from pathlib import Path

LINE = (
    "Char cabbage wedges 4 minutes a side in a ripping-hot dry pan until "
    "edges blacken, spoon over foaming brown butter and lemon juice, serve "
    "steaming and glossy."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
