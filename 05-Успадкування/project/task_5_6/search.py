from project.task_5_6.person import Person
from project.task_5_6.student import Student


def find_students(people: list[Person]) -> list[Student]:
    return [person for person in people if isinstance(person, Student)]
