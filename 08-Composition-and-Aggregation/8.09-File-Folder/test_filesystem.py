
import unittest
from filesystem import File, Folder


class TestFileSystem(unittest.TestCase):
    def setUp(self):
        self.root = Folder("root")
        docs = Folder("docs")

        docs.add(File("notes.txt", 12))
        self.root.add(docs)
        self.root.add(File("photo.png", 30))

    def test_total_size_and_count(self):
        self.assertEqual(self.root.total_size(), 42)
        self.assertEqual(self.root.count_files(), 2)

    def test_find_path(self):
        self.assertEqual(
            self.root.find("notes.txt"),
            "root/docs/notes.txt"
        )

    def test_missing_name(self):
        self.assertIsNone(self.root.find("missing.txt"))

    def test_reject_cycle(self):
        child = Folder("child")
        self.root.add(child)

        with self.assertRaises(ValueError):
            child.add(self.root)


if __name__ == "__main__":
    unittest.main()
