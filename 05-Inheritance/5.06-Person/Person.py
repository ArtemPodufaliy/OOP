
"""Класи людей, студентів та викладачів."""


class Person:
    """Базовий клас людини."""

    def __init__(self, surname, age):
        if not isinstance(surname, str) or not surname.strip():
            raise ValueError("Прізвище не може бути порожнім")

        if not isinstance(age, int) or isinstance(age, bool) or age < 0:
            raise ValueError("Вік повинен бути невід'ємним числом")

        self.surname = surname.strip()
        self.age = age

    def info(self):
        return f"Прізвище: {self.surname}, вік: {self.age}"


class Student(Person):
    """Клас студента."""

    def __init__(self, surname, age, group):
        super().__init__(surname, age)

        if not isinstance(group, str) or not group.strip():
            raise ValueError("Потрібно вказати групу")

        self.group = group.strip()

    def info(self):
        return super().info() + f", група: {self.group}"


class Teacher(Person):
    """Клас викладача."""

    def __init__(self, surname, age, department):
        super().__init__(surname, age)

        if not isinstance(department, str) or not department.strip():
            raise ValueError("Потрібно вказати кафедру")

        self.department = department.strip()

    def info(self):
        return super().info() + f", кафедра: {self.department}"


def get_students(people):
    """Повертає зі списку тільки студентів."""
    return [person for person in people if isinstance(person, Student)]


if __name__ == "__main__":
    people = [
        Student("Іваненко", 19, "КН-21"),
        Teacher("Петренко", 45, "Інформатики"),
        Student("Шевченко", 20, "КН-22")
    ]

    for person in people:
        print(person.info())

    print("Кількість студентів:", len(get_students(people)))

