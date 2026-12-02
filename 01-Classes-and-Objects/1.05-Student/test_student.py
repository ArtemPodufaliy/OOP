
"""Тести до задачі 1.5."""
import unittest

from ch01_classes.student import Student


class TestStudent(unittest.TestCase):
    """Тести класу Student."""

    def test_add_grade(self):
        """Додавання оцінки."""
        s = Student("Андрій")
        s.add_grade(10)
        self.assertEqual(s.best(), 10)

    def test_average(self):
        """Обчислення середнього бала."""
        s = Student("Андрій")
        s.add_grade(10)
        s.add_grade(8)
        self.assertEqual(s.average(), 9)

    def test_best_grade(self):
        """Пошук найкращої оцінки."""
        s = Student("Андрій")
        s.add_grade(7)
        s.add_grade(12)
        s.add_grade(9)
        self.assertEqual(s.best(), 12)

    def test_independent_students(self):
        """Студенти мають окремі оцінки."""
        a = Student("Андрій")
        b = Student("Олег")
        a.add_grade(12)
        self.assertEqual(b.average(), 0)


if __name__ == "__main__":
    unittest.main()
