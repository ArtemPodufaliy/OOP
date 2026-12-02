
"""Тести для протоколу Drawable."""
import unittest
from drawable import Drawable, Circle, Label, NotDrawable, render_all


class TestDrawable(unittest.TestCase):
    def test_classes_do_not_inherit_protocol(self):
        self.assertNotIn(Drawable, Circle.__bases__)
        self.assertNotIn(Drawable, Label.__bases__)

    def test_render_matching_objects(self):
        result = render_all([Circle(2), Label("Тест"), NotDrawable()])
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], "Коло радіуса 2")

    def test_empty_list(self):
        self.assertEqual(render_all([]), [])

    def test_invalid_circle(self):
        with self.assertRaises(ValueError):
            Circle(0)


if __name__ == "__main__":
    unittest.main()
