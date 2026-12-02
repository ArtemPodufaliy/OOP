
"""Тести для сховищ."""
import unittest
from storage import Storage, MemoryStorage, CountingStorage, backup


class TestStorage(unittest.TestCase):
    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Storage()

    def test_save_load_delete(self):
        store = MemoryStorage()
        store.save("a", 10)
        self.assertEqual(store.load("a"), 10)
        store.delete("a")
        with self.assertRaises(KeyError):
            store.load("a")

    def test_missing_key(self):
        with self.assertRaises(KeyError):
            MemoryStorage().load("missing")

    def test_counting_and_backup(self):
        src = MemoryStorage()
        dst = CountingStorage(MemoryStorage())
        src.save("x", 5)
        backup(src, dst)
        self.assertEqual(dst.load("x"), 5)
        self.assertEqual(dst.counts["save"], 1)


if __name__ == "__main__":
    unittest.main()
