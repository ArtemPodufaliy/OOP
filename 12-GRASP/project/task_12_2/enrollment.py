from dataclasses import dataclass


@dataclass(frozen=True)
class Enrollment:
    """Information Expert: stores data of one enrollment."""

    student: str
    course: str
