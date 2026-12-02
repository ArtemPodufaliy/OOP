
"""Тести до задачі 3.8."""

import unittest

from student import Student


class TestStudent(unittest.TestCase):
    """Тести класу Student."""

    def test_create_student(self):
        student = Student(1, "Іван")
        self.assertEqual(student.id, 1)
        self.assertEqual(student.name, "Іван")

    def test_change_name(self):
        student = Student(1, "Іван")
        student.name = "Петро"
        self.assertEqual(student.name, "Петро")

    def test_add_grade(self):
        student = Student(1, "Олена")
        student.add_grade(90)
        self.assertEqual(student.grades, (90,))

    def test_grades_are_tuple(self):
        student = Student(1, "Іван")
        student.add_grade(80)

        self.assertIsInstance(student.grades, tuple)

    def test_invalid_grade(self):
        student = Student(1, "Іван")

        with self.assertRaises(ValueError):
            student.add_grade(120)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Student(1, " ")

    def test_id_read_only(self):
        student = Student(1, "Іван")

        with self.assertRaises(AttributeError):
            student.id = 5


if __name__ == "__main__":
    unittest.main()
