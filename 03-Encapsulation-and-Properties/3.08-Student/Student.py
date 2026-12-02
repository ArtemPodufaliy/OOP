
"""Клас для зберігання даних студента."""


class Student:
    """Представляє студента та його оцінки."""

    def __init__(self, student_id, name):
        """Створює студента."""
        if isinstance(student_id, bool) or not isinstance(student_id, int):
            raise ValueError("ID повинен бути цілим числом")

        self._id = student_id
        self._grades = []
        self.name = name

    @property
    def id(self):
        """Повертає ID студента."""
        return self._id

    @property
    def name(self):
        """Повертає ім'я студента."""
        return self._name

    @name.setter
    def name(self, value):
        """Перевіряє та встановлює ім'я."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Ім'я не може бути порожнім")

        self._name = value.strip()

    @property
    def grades(self):
        """Повертає оцінки у вигляді кортежу."""
        return tuple(self._grades)

    def add_grade(self, grade):
        """Додає нову оцінку."""
        if isinstance(grade, bool) or not isinstance(grade, int):
            raise ValueError("Оцінка повинна бути цілим числом")

        if grade < 1 or grade > 100:
            raise ValueError("Оцінка повинна бути від 1 до 100")

        self._grades.append(grade)


if __name__ == "__main__":
    student1 = Student(1, "Іван")
    student2 = Student(2, "Олена")
    student3 = Student(3, "Петро")

    student1.add_grade(90)
    student1.add_grade(85)

    student2.add_grade(95)
    student3.add_grade(75)

    print(student1.id, student1.name, student1.grades)
    print(student2.id, student2.name, student2.grades)
    print(student3.id, student3.name, student3.grades)

