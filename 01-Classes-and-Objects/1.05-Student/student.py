class Student:
    """Student with a surname and a list of grades."""

    PASSING_GRADE = 60
    MAX_GRADE = 100

    def __init__(self, surname: str):
        self.surname = surname
        self.grades: list[int] = []

    def add_grade(self, grade: int):
        if grade < 0 or grade > self.MAX_GRADE:
            raise ValueError("Grade must be between 0 and 100.")

        self.grades.append(grade)

    def average(self) -> float:
        if not self.grades:
            return 0.0

        return sum(self.grades) / len(self.grades)

    def best(self) -> int | None:
        return max(self.grades, default=None)

    def has_debt(self) -> bool:
        return any(grade < self.PASSING_GRADE for grade in self.grades)
