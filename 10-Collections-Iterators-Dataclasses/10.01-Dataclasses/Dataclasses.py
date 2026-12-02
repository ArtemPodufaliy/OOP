from dataclasses import dataclass


# Клас для зберігання координат точки
@dataclass
class Point:
    x: float
    y: float

    def distance(self, other):
        # Обчислюємо відстань між двома точками
        return ((self.x - other.x) ** 2 +
                (self.y - other.y) ** 2) ** 0.5


# Клас для зберігання інформації про студента
@dataclass
class Student:
    name: str
    age: int
    grade: float

    def passed(self):
        return self.grade >= 60


if __name__ == "__main__":
    p1 = Point(2, 3)
    p2 = Point(5, 7)

    print("Відстань:", p1.distance(p2))

    student = Student("Артем", 18, 85)
    print(student)
    print("Склав іспит:", student.passed())
