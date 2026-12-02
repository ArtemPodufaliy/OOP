
"""Тести класу Config."""

import unittest

from config import Config


class TestConfig(unittest.TestCase):
    """Перевірка роботи класу Config."""

    def test_default_value(self):
        config = Config()
        self.assertEqual(config.get("theme"), "light")

    def test_custom_value(self):
        config = Config({"theme": "dark"})
        self.assertEqual(config.get("theme"), "dark")

    def test_missing_key(self):
        config = Config()
        self.assertIsNone(config.get("unknown"))

    def test_change_setting(self):
        config = Config()
        config.set("theme", "dark")
        self.assertEqual(config.get("theme"), "dark")

    def test_independent_objects(self):
        config1 = Config({"theme": "dark"})
        config2 = Config({"theme": "light"})

        config1.set("theme", "blue")

        self.assertEqual(config1.get("theme"), "blue")
        self.assertEqual(config2.get("theme"), "light")

    def test_invalid_settings(self):
        with self.assertRaises(ValueError):
            Config("dark")


if __name__ == "__main__":
    unittest.main()

"""Тести класу Config."""

import unittest

from config import Config


class TestConfig(unittest.TestCase):
    """Перевірка роботи класу Config."""

    def test_default_value(self):
        config = Config()
        self.assertEqual(config.get("theme"), "light")

    def test_custom_value(self):
        config = Config({"theme": "dark"})
        self.assertEqual(config.get("theme"), "dark")

    def test_missing_key(self):
        config = Config()
        self.assertIsNone(config.get("unknown"))

    def test_change_setting(self):
        config = Config()
        config.set("theme", "dark")
        self.assertEqual(config.get("theme"), "dark")

    def test_independent_objects(self):
        config1 = Config({"theme": "dark"})
        config2 = Config({"theme": "light"})

        config1.set("theme", "blue")

        self.assertEqual(config1.get("theme"), "blue")
        self.assertEqual(config2.get("theme"), "light")

    def test_invalid_settings(self):
        with self.assertRaises(ValueError):
            Config("dark")


if __name__ == "__main__":
    unittest.main()
