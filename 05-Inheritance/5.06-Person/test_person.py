
"""Тести для класів людей."""

import unittest

from person import Person, Student, Teacher, get_students


class TestPerson(unittest.TestCase):

    def test_person_info(self):
        person = Person("Іваненко", 25)

        self.assertEqual(person.info(), "Прізвище: Іваненко, вік: 25")

    def test_student_info(self):
        student = Student("Іваненко", 19, "КН-21")

        self.assertIn("група: КН-21", student.info())

    def test_teacher_info(self):
        teacher = Teacher("Петренко", 45, "Інформатики")

        self.assertIn("кафедра: Інформатики", teacher.info())

    def test_get_students(self):
        people = [
            Student("Іваненко", 19, "КН-21"),
            Teacher("Петренко", 45, "Інформатики"),
            Student("Шевченко", 20, "КН-22")
        ]

        students = get_students(people)

        self.assertEqual(len(students), 2)
        self.assertTrue(all(isinstance(item, Student) for item in students))

    def test_inheritance(self):
        student = Student("Іваненко", 19, "КН-21")

        self.assertIsInstance(student, Student)
        self.assertIsInstance(student, Person)

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            Person("Іваненко", -5)


if __name__ == "__main__":
    unittest.main()
