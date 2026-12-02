
import unittest
from report import ReportData, TextFormatter, CsvFormatter, Report


class MemorySaver:
    """Зберігає результат у пам'яті замість файлу."""

    def __init__(self):
        self.saved = []

    def save(self, content):
        self.saved.append(content)


class TestReport(unittest.TestCase):

    def test_calculate_total(self):
        data = ReportData([10, 20, 30])
        self.assertEqual(data.total(), 60)

    def test_calculate_average(self):
        data = ReportData([10, 20, 30])
        self.assertEqual(data.average(), 20)

    def test_empty_data(self):
        data = ReportData([])
        self.assertEqual(data.average(), 0)
        self.assertEqual(data.total(), 0)

    def test_text_formatter(self):
        result = TextFormatter().format(ReportData([5, 5]))
        self.assertIn("Сума: 10", result)

    def test_csv_formatter(self):
        result = CsvFormatter().format(ReportData([2, 4]))
        self.assertEqual(result, "sum,average\n6,3")

    def test_memory_saver(self):
        saver = MemorySaver()
        report = Report(TextFormatter(), saver)

        result = report.create(ReportData([5, 5]))

        self.assertEqual(saver.saved[0], result)


if __name__ == "__main__":
    unittest.main()
