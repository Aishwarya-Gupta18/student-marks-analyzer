"""Tests for the marks analyzer."""

import tempfile
import unittest
from pathlib import Path

from analyzer import load_marks, summarize


class AnalyzerTests(unittest.TestCase):
    def test_summary(self):
        report = summarize([("A", 80), ("B", 100)])
        self.assertIn("Average: 90.00", report)
        self.assertIn("Highest: 100.00 (B)", report)

    def test_tied_highest(self):
        self.assertIn("Highest: 90.00 (A, B)", summarize([("A", 90), ("B", 90)]))

    def test_invalid_marks(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "marks.csv"
            path.write_text("name,marks\nA,101\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_marks(path)

    def test_sample_data(self):
        self.assertEqual(len(load_marks(Path(__file__).with_name("students.csv"))), 5)


if __name__ == "__main__":
    unittest.main()
