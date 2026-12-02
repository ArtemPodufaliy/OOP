
"""Тести для різних форматів документів."""

import unittest

from documents import Document, PlainText, Markdown, Html


class TestDocuments(unittest.TestCase):

    def setUp(self):
        self.elements = [
            {"type": "heading", "text": "Мій документ"},
            {"type": "paragraph", "text": "Приклад тексту."},
            {"type": "list", "text": ["Перший", "Другий"]}
        ]

    def test_plain_text(self):
        result = PlainText().render(self.elements)

        self.assertIn("Мій документ", result)
        self.assertIn("- Перший", result)

    def test_markdown(self):
        result = Markdown().render(self.elements)

        self.assertIn("# Мій документ", result)
        self.assertIn("- Другий", result)

    def test_html(self):
        result = Html().render(self.elements)

        self.assertIn("<h1>Мій документ</h1>", result)
        self.assertIn("<p>Приклад тексту.</p>", result)
        self.assertIn("<ul>", result)

    def test_empty_document(self):
        self.assertEqual(PlainText().render([]), "")
        self.assertEqual(Markdown().render([]), "")
        self.assertEqual(Html().render([]), "")

    def test_unknown_element(self):
        elements = [{"type": "image", "text": "photo.png"}]

        with self.assertRaises(ValueError):
            PlainText().render(elements)

    def test_inheritance(self):
        self.assertIsInstance(PlainText(), Document)
        self.assertIsInstance(Markdown(), Document)
        self.assertIsInstance(Html(), Document)


if __name__ == "__main__":
    unittest.main()
