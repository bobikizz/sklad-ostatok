import csv
import tempfile
import unittest
from pathlib import Path
from report import aggregate, build_report, load_rows


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.source = Path(self.temp.name) / "input.csv"
        self.target = Path(self.temp.name) / "result.csv"

    def write(self, text):
        self.source.write_text(text, encoding="utf-8")

    def test_sum(self):
        self.assertEqual(aggregate([("A01", "Paint", 10), ("A01", "Paint", 7)]), [("A01", "Paint", 17)])

    def test_sort(self):
        self.assertEqual(aggregate([("B02", "Primer", 5), ("A01", "Paint", 10)]), [("A01", "Paint", 10), ("B02", "Primer", 5)])

    def test_empty(self):
        self.write("sku,name,qty\n")
        self.assertEqual(load_rows(self.source), [])

    def test_invalid_quantity(self):
        self.write("sku,name,qty\nA01,Paint,abc\n")
        with self.assertRaises(ValueError):
            load_rows(self.source)

    def test_negative_quantity(self):
        self.write("sku,name,qty\nA01,Paint,-1\n")
        with self.assertRaises(ValueError):
            load_rows(self.source)

    def test_export(self):
        self.write("sku,name,qty\nA01,Paint,10\nA01,Paint,7\n")
        build_report(self.source, self.target)
        with self.target.open(encoding="utf-8", newline="") as file:
            self.assertEqual(list(csv.reader(file)), [["sku", "name", "qty"], ["A01", "Paint", "17"]])


if __name__ == "__main__":
    unittest.main()
