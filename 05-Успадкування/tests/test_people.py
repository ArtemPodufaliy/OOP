from project.task_5_6.person import Person
from project.task_5_6.search import find_students
from project.task_5_6.student import Student
from project.task_5_6.teacher import Teacher


def test_student_info():
    assert Student("Koval", 19, "A1").info() == "Koval, 19, group A1"


def test_teacher_is_person():
    assert isinstance(Teacher("Bondar", 40, "Math"), Person)


def test_find_students():
    student = Student("Koval", 19, "A1")
    people = [student, Teacher("Bondar", 40, "Math"), Person("Ivanov", 30)]

    assert find_students(people) == [student]
