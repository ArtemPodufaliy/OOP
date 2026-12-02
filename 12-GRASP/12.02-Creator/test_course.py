"""Тести до завдання 12.2."""

import unittest
from course import Course


class TestCourse(unittest.TestCase):

    def test_enroll_student(self):
        course = Course("Python", 2)
        course.enroll("Артем")
        self.assertIn("Артем", course.students())

    def test_course_capacity(self):
        course = Course("Python", 1)
        course.enroll("Іван")

        with self.assertRaises(ValueError):
            course.enroll("Петро")

    def test_duplicate_student(self):
        course = Course("Python", 2)
        course.enroll("Іван")

        with self.assertRaises(ValueError):
            course.enroll("Іван")


if __name__ == "__main__":
    unittest.main()
