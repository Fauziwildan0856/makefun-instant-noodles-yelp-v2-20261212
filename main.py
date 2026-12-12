# SPDX-License-Identifier: MIT
"""Write the one-line Yelp review entry for the instant noodles bounty."""

import os
from pathlib import Path

ENTRY = (
    "★★☆☆☆ Best-before: March. Opened 2:03 a.m. in December, "
    "seasoning sachet left sealed for 'health,' then he wrote "
    "'eat better' on the list and restocked the drawer with "
    "eleven more of me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt read-back does not match the entry"
    assert 1 <= len(written) <= 199, (
        f"entry length {len(written)} is outside the 1-199 character gate"
    )
    assert "\n" not in written and "\r" not in written, (
        "entry must be a single line with no newline characters"
    )
    assert written.startswith("★"), "entry must open with its star rating"
    print(f"Wrote {entry_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
