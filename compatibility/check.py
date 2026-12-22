"""Validate the public compatibility table using only the standard library."""
import csv
from pathlib import Path
import re
import sys

HEADER = "program version mac macOS minus196 graphics result observation".split()
GRAPHICS = {"DXMT", "D3DMetal", "DXVK", "Wine", "Auto", "Unknown"}
RESULTS = {"Runs", "Partial", "Fails"}


def validate(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, []) != HEADER:
        raise ValueError("Restore the original header")
    seen = {}
    for row in rows:
        number = rows.line_num
        if len(row) != len(HEADER):
            raise ValueError(f"Line {number}: expected 8 fields. Quote text containing commas.")
        for field, value in zip(HEADER, row):
            if (not value or value.strip() != value or not value.isprintable()
                    or value.startswith(("=", "+", "-", "@"))):
                raise ValueError(f"Line {number}: check {field} for missing text, whitespace or formula prefixes")
        for index in (3, 4):
            if not (index == 4 and row[index] == "Unknown") and not re.fullmatch(r"[0-9]+(\.[0-9]+){0,3}", row[index]):
                raise ValueError(f"Line {number}: expected a numeric {HEADER[index]} version")
        if row[5] not in GRAPHICS or row[6] not in RESULTS:
            raise ValueError(f"Line {number}: check graphics and result against the guide")
        key = tuple(value.casefold() for value in row[:7])
        if key in seen:
            raise ValueError(f"Line {number}: same setup and result as line {seen[key]}. Expand that observation.")
        seen[key] = number
    if not seen:
        raise ValueError("Missing reports")
    return len(seen)


if __name__ == "__main__":
    try:
        with Path(__file__).with_name("reports.csv").open(encoding="utf-8", newline="") as stream:
            print(f"Checked {validate(stream)} reports.")
    except (csv.Error, ValueError, OSError) as exc:
        sys.exit(str(exc))
