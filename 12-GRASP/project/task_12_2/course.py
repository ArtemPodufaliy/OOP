from project.task_12_2.enrollment import Enrollment


class Course:
    """Creator: contains enrollments, so it creates them."""

    def __init__(self, title: str, capacity: int):
        """Create a course."""
        if capacity <= 0:
            raise ValueError("Capacity must be positive.")

        self.title = title
        self._capacity = capacity
        self._enrollments: list[Enrollment] = []

    def enroll(self, student: str) -> Enrollment:
        """Add a student to the course."""
        if student in self.students():
            raise ValueError("Student is already enrolled.")

        if len(self._enrollments) >= self._capacity:
            raise ValueError("Course is full.")

        enrollment = Enrollment(student, self.title)
        self._enrollments.append(enrollment)

        return enrollment

    def students(self) -> tuple[str, ...]:
        """Return enrolled students."""
        return tuple(item.student for item in self._enrollments)
