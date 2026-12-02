import unittest
from task_10_1 import Point, Student


class TestPointStudent(unittest.TestCase):

    def test_point_distance(self):
        p1 = Point(0, 0)
        p2 = Point(3, 4)
        self.assertEqual(p1.distance(p2), 5)

    def test_student_passed(self):
        student = Student("Іван", 18, 75)
        self.assertTrue(student.passed())

    def test_student_failed(self):
        student = Student("Олег", 19, 40)
        self.assertFalse(student.passed())


if __name__ == "__main__":
    unittest.main()
