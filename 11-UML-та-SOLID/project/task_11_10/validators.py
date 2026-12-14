from abc import ABC, abstractmethod

from project.task_11_10.user import User


class Validator(ABC):
    """Rule that a user must follow."""

    @abstractmethod
    def validate(self, user: User) -> str | None:
        """Return an error message or None."""


class EmailValidator(Validator):
    """Email must contain '@'."""

    def validate(self, user: User) -> str | None:
        return None if "@" in user.email else "Incorrect email."


class PasswordValidator(Validator):
    """Password must be long enough."""

    MIN_LENGTH = 8

    def validate(self, user: User) -> str | None:
        if len(user.password) < self.MIN_LENGTH:
            return "Password is too short."

        return None
