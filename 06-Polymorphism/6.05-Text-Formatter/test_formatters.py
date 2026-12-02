
"""Тести для форматувальників."""

import unittest

from formatters import (
    UpperFormatter,
    ReverseFormatter,
    TrimFormatter,
    CensorFormatter,
    Pipeline
)


class TestFormatters(unittest.TestCase):
    """Перевірка роботи форматувальників."""

    def test_upper(self):
        formatter = UpperFormatter()
        self.assertEqual(formatter.format("hello"), "HELLO")

    def test_reverse(self):
        formatter = ReverseFormatter()
        self.assertEqual(formatter.format("hello"), "olleh")

    def test_trim(self):
        formatter = TrimFormatter()
        self.assertEqual(formatter.format("  hello  "), "hello")

    def test_censor(self):
        formatter = CensorFormatter(["bad"])
        self.assertEqual(formatter.format("bad word"), "*** word")

    def test_pipeline(self):
        pipeline = Pipeline([
            TrimFormatter(),
            UpperFormatter()
        ])

        self.assertEqual(pipeline.format("  hello  "), "HELLO")

    def test_empty_text(self):
        formatter = UpperFormatter()
        self.assertEqual(formatter.format(""), "")

    def test_invalid_text(self):
        formatter = UpperFormatter()

        with self.assertRaises(TypeError):
            formatter.format(123)

    def test_empty_pipeline(self):
        pipeline = Pipeline([])
        self.assertEqual(pipeline.format("hello"), "hello")


if __name__ == "__main__":
    unittest.main()
