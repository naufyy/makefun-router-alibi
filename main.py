#!/usr/bin/env python3
"""The Router's Alibi: one funny line, the WiFi router's excuse for dropping
the connection at the worst possible moment. Writes the entry to
/output/entry.txt (140 characters or fewer)."""

import pathlib

ENTRY = "I didn't drop you mid-interview \u2014 my little green light blinked twice, filed for overtime, and left your interview on hold."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
