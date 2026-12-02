
"""Тести для менеджера плагінів."""
import unittest
from plugins import Plugin, UpperPlugin, ExclamationPlugin, PluginManager


class TestPlugins(unittest.TestCase):
    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Plugin()

    def test_register_and_run(self):
        manager = PluginManager()
        manager.register(UpperPlugin)
        manager.register(ExclamationPlugin)
        self.assertEqual(manager.run_all("привіт"), "ПРИВІТ!")

    def test_wrong_class(self):
        class Other:
            pass

        with self.assertRaises(TypeError):
            PluginManager().register(Other)

    def test_no_plugins(self):
        self.assertEqual(PluginManager().run_all("текст"), "текст")


if __name__ == "__main__":
    unittest.main()
