"""Check a delimited UTF-8 table without printing its contents."""

import argparse
import csv
import sys


def check(stream, delimiter=","):
    rows = csv.reader(stream, delimiter=delimiter, strict=True)
    count = 0
    issues = 0

    def report(message):
        nonlocal issues
        if issues < 10:
            print(message, file=sys.stderr)
        issues += 1

    try:
        header = next(rows, None)
        if not header:
            report("Missing header")
            return 1
        seen = set()
        for i, name in enumerate(header, start=1):
            key = name.strip().casefold()
            if not key:
                report(f"Header column {i} is blank")
            elif key in seen:
                report(f"Header column {i} duplicates an earlier column")
            seen.add(key)

        for count, row in enumerate(rows, start=1):
            if len(row) != len(header):
                report(f"Data row {count} (ends on line {rows.line_num}): "
                       f"expected {len(header)} fields, found {len(row)}")
    except csv.Error:
        report(f"CSV parsing failed near line {rows.line_num} (format or field size)")
        return 1

    print(f"Rows: {count} | Columns: {len(header)} | Issues: {issues}")
    return int(issues > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="UTF-8 file with a header row")
    parser.add_argument("-d", "--delimiter", default=",", choices=[",", ";", "tab", "|"])
    args = parser.parse_args()
    delimiter = "\t" if args.delimiter == "tab" else args.delimiter
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            return check(stream, delimiter)
    except (OSError, UnicodeError):
        print("Cannot read input as a UTF-8 file", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
