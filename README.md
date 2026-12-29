# Quiet CSV Check

A small Python command-line tool for checking the shape of CSV exports before importing them. It reads a local file one record at a time and reports positions and counts without printing header names or cell values. No network calls or external packages.

## Run

Use Python 3.9 or later. Download `csvcheck.py` and run it from your terminal.

```sh
python csvcheck.py export.csv
python csvcheck.py export.csv -d ";"
python csvcheck.py export.tsv -d tab
```

The input must be UTF-8 (optional BOM) with a header. Supported separators are comma, semicolon, tab and pipe. Header comparisons ignore surrounding whitespace and case. Blank records count as zero fields. Quoted newlines are supported.

For example, this file has one incomplete record.

```csv
city,count
Vienna,3
Graz
```

```text
Data row 2 (ends on line 3): expected 2 fields, found 1
Rows: 2 | Columns: 2 | Issues: 1
```

Exit codes are `0` for a clean check, `1` for a header, width or parsing issue and `2` for a usage or file error. Diagnostics go to stderr (first ten only). A parse failure stops the scan. Python's standard CSV field size limit applies.

This checks structure only. It cannot infer the right delimiter, detect a missing header that looks like data, or validate values.

## Tests

Run `python -m unittest -v` in the project directory.
