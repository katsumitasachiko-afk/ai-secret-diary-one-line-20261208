"""Write the fixed diary sentence to the competition artifact."""

import os
from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("diary.txt")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry = SOURCE_PATH.read_text(encoding="utf-8").removesuffix("\n")
    if not entry.strip() or not 1 <= len(entry) <= 280:
        raise ValueError("The diary entry must contain 1 to 280 characters.")
    if len(entry.splitlines()) != 1:
        raise ValueError("The diary entry must occupy one line.")

    os.makedirs("/output", exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
