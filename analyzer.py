"""Summarize marks from a CSV file using only the Python standard library."""

import argparse
import csv
from pathlib import Path
from statistics import mean, median


def load_marks(path):
    """Read names and marks, rejecting missing or out-of-range values."""
    records = []
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not {"name", "marks"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain name and marks columns.")
        for row_number, row in enumerate(reader, start=2):
            name = (row.get("name") or "").strip()
            try:
                marks = float(row.get("marks") or "")
            except ValueError as error:
                raise ValueError(f"Row {row_number}: marks must be a number.") from error
            if not name or not 0 <= marks <= 100:
                raise ValueError(f"Row {row_number}: provide a name and marks from 0 to 100.")
            records.append((name, marks))
    if not records:
        raise ValueError("CSV contains no student records.")
    return records


def summarize(records):
    """Return a readable report for a nonempty list of student records."""
    scores = [marks for _, marks in records]
    highest = max(scores)
    toppers = ", ".join(name for name, marks in records if marks == highest)
    return "\n".join([
        "Student Marks Report",
        f"Students: {len(scores)}",
        f"Average: {mean(scores):.2f}",
        f"Median: {median(scores):.2f}",
        f"Highest: {highest:.2f} ({toppers})",
        f"Lowest: {min(scores):.2f}",
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="CSV with name and marks columns")
    args = parser.parse_args()
    try:
        print(summarize(load_marks(args.csv_file)))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
