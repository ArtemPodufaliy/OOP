
class Student:
    """Клас для зберігання оцінок студента."""

    def __init__(self, surname):
        self.surname = surname
        self.grades = []  # Список оцінок

    # Додавання оцінки
    def add_grade(self, g):
        if g < 0 or g > 100:
            raise ValueError("Оцінка має бути від 0 до 100")
        self.grades.append(g)

    # Обчислення середнього бала
    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    # Пошук найкращої оцінки
    def best(self):
        if len(self.grades) == 0:
            return None
        return max(self.grades)

    # Перевірка наявності боргів
    def has_debt(self):
        return any(g < 60 for g in self.grades)


# Створення трьох студентів
s1 = Student("Петренко")
s2 = Student("Іваненко")
s3 = Student("Коваленко")

s1.add_grade(90)
s1.add_grade(85)

s2.add_grade(55)
s2.add_grade(70)

print("Середній бал s1:", s1.average())
print("Найкраща оцінка s1:", s1.best())
print("Чи є борг у s2:", s2.has_debt())
print("Оцінки s3:", s3.grades)
