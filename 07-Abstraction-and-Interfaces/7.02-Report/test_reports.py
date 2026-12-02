
"""Тести для звітів."""
import unittest
from reports import Report, SalesReport, InventoryReport


class TestReports(unittest.TestCase):
    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Report()

    def test_sales_total(self):
        report = SalesReport({"Книга": 100, "Зошит": 50})
        self.assertIn("Разом: 150.00", report.build())

    def test_inventory_footer(self):
        report = InventoryReport({"Олівець": 4})
        self.assertTrue(report.build().endswith("=== КІНЕЦЬ ==="))

    def test_invalid_sales(self):
        with self.assertRaises(ValueError):
            SalesReport({"Товар": -1})


if __name__ == "__main__":
    unittest.main()
