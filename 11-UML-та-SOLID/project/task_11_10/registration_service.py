from project.task_11_10.abstractions import Notifier, UserRepository
from project.task_11_10.user import User
from project.task_11_10.validators import Validator


class RegistrationService:
    """Validates, saves and notifies a new user."""

    def __init__(self, validators: list[Validator],
                 repository: UserRepository, notifier: Notifier):
        self._validators = list(validators)
        self._repository = repository
        self._notifier = notifier

    def register(self, user: User) -> list[str]:
        """Return errors. The user is saved if there are none."""
        errors = self._validate(user)

        if errors:
            return errors

        self._repository.save(user)
        self._notifier.notify(user, "Welcome!")

        return []

    def _validate(self, user: User) -> list[str]:
        messages = (rule.validate(user) for rule in self._validators)

        return [message for message in messages if message]
