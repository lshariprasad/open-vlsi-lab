"""Check a numeric VTC CSV in one pass, without rewriting it."""
import argparse
import csv
import math


def validate(stream):
    rows = csv.reader(stream, strict=True)
    header = next(rows, [])
    names = [name.strip().casefold() for name in header]
    if len(names) < 2 or not all(names):
        raise ValueError("expected at least two named columns")
    if len(set(names)) != len(names):
        raise ValueError("duplicate signal label")
    count = 0
    for row in rows:
        if len(row) != len(names):
            raise ValueError(f"line {rows.line_num}: wrong column count")
        try:
            finite = all(math.isfinite(float(cell)) for cell in row)
        except ValueError:
            finite = False
        if not finite:
            raise ValueError(f"line {rows.line_num}: expected finite numbers")
        count += 1
    if not count:
        raise ValueError("no samples")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
            print(f"Validated {validate(source)} rows")
    except (ValueError, csv.Error, OSError) as error:
        parser.error(str(error))
