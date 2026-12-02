"""Завдання 12.2. Принцип Creator."""


class Enrollment:
    """Зберігає інформацію про запис студента."""

    def __init__(self, student):
        self.student = student


class Course:
    """Creator: курс створює записи Enrollment для студентів."""

    def __init__(self, title, capacity):
        if capacity <= 0:
            raise ValueError("Місткість має бути більшою за нуль")

        self.title = title
        self.capacity = capacity
        self._enrollments = []

    def enroll(self, student):
        """Записує студента на курс."""
        if student in self.students():
            raise ValueError("Студент уже записаний")

        if len(self._enrollments) >= self.capacity:
            raise ValueError("На курсі немає вільних місць")

        self._enrollments.append(Enrollment(student))

    def students(self):
        """Повертає незмінний список студентів."""
        return tuple(item.student for item in self._enrollments)


if __name__ == "__main__":
    course = Course("Python", 2)
    course.enroll("Артем")
    course.enroll("Іван")

    assert len(course.students()) == 2
    assert course.students()[0] == "Артем"
    assert isinstance(course.students(), tuple)

    print("Завдання 12.2 виконано")
