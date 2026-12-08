import pytest

from project.student import Student


def test_average_and_best():
    student = Student("Koval")
    student.add_grade(70)
    student.add_grade(90)

    assert student.average() == 80
    assert student.best() == 90


def test_empty_student_has_no_grades():
    student = Student("Koval")

    assert student.average() == 0
    assert student.best() is None
    assert not student.has_debt()


def test_has_debt_when_grade_below_60():
    student = Student("Koval")
    student.add_grade(59)

    assert student.has_debt()


def test_incorrect_grade_raises_error():
    with pytest.raises(ValueError):
        Student("Koval").add_grade(101)
