# Student Marks Analyzer

A beginner Python command-line project that reads a CSV file and reports the class average, median, highest and lowest marks. The included student names and marks are fictional examples.

## Run locally

Install Python 3, open a terminal in this folder, and run:

```bash
python analyzer.py students.csv
```

Example output:

```text
Student Marks Report
Students: 5
Average: 86.00
Median: 88.00
Highest: 95.00 (Anushka)
Lowest: 74.00
```

## Run tests

```bash
python -m unittest -v
```

## Try your own data

Create a CSV with `name,marks` as its first row. Marks must be between 0 and 100. Run `python analyzer.py your_file.csv`. Use fictional data when sharing examples publicly.

## What to learn

- `analyzer.py` reads CSV files, validates values, and calculates statistics.
- `students.csv` contains sample data.
- `test_analyzer.py` checks the main behavior with automated tests.

## Practice ideas

Add a pass percentage, a grade column, or a chart. Make one change at a time and run the tests after each change.
