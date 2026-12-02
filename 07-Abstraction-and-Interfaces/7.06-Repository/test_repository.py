
"""Тести для репозиторію."""
import unittest
from repository import Repository, Student, InMemoryRepository


class TestRepository(unittest.TestCase):
    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Repository()

    def test_add_get_all(self):
        repo = InMemoryRepository()
        student = Student(1, "Олена")
        repo.add(student)
        self.assertEqual(repo.get(1), student)
        self.assertEqual(repo.all(), [student])

    def test_duplicate_id(self):
        repo = InMemoryRepository()
        repo.add(Student(1, "Олена"))
        with self.assertRaises(ValueError):
            repo.add(Student(1, "Іван"))

    def test_remove_missing(self):
        with self.assertRaises(KeyError):
            InMemoryRepository().remove(10)


if __name__ == "__main__":
    unittest.main()
