
"""Тести для файлових інтерфейсів."""
import unittest
from filesystem import Readable, Writable, MemoryFile, ReadOnlyFile, copy


class TestFileSystem(unittest.TestCase):
    def test_abstract_interfaces(self):
        with self.assertRaises(TypeError):
            Readable()

        with self.assertRaises(TypeError):
            Writable()

    def test_copy_content(self):
        source = ReadOnlyFile("текст")
        target = MemoryFile()
        copy(source, target)
        self.assertEqual(target.read(), "текст")

    def test_read_only_source(self):
        source = ReadOnlyFile("старий текст")
        self.assertEqual(source.read(), "старий текст")

    def test_invalid_destination(self):
        with self.assertRaises(TypeError):
            copy(ReadOnlyFile("текст"), ReadOnlyFile("інший"))

    def test_invalid_source(self):
        with self.assertRaises(TypeError):
            copy(object(), MemoryFile())


if __name__ == "__main__":
    unittest.main()
