
from abc import ABC, abstractmethod


class User:
    """Дані користувача."""

    def __init__(self, name, email):
        self.name = name
        self.email = email


class Validator(ABC):
    """Базовий клас перевірки."""

    @abstractmethod
    def validate(self, user):
        pass


class NameValidator(Validator):
    def validate(self, user):
        return bool(user.name.strip())


class EmailValidator(Validator):
    def validate(self, user):
        return (
            "@" in user.email
            and "." in user.email.split("@")[-1]
        )


class UserRepository(ABC):
    @abstractmethod
    def save(self, user):
        pass


class Notifier(ABC):
    @abstractmethod
    def send(self, user):
        pass


class RegistrationService:
    """Сервіс реєстрації користувачів."""

    def __init__(self, validators, repository, notifier):
        self.validators = validators
        self.repository = repository
        self.notifier = notifier

    def register(self, user):
        # Перевіряємо всі правила.
        for validator in self.validators:
            if not validator.validate(user):
                raise ValueError("Некоректні дані користувача")

        # Зберігаємо користувача.
        self.repository.save(user)

        # Надсилаємо повідомлення.
        self.notifier.send(user)

        return True


# Демонстраційні класи для перевірки.
class InMemoryRepository:
    def __init__(self):
        self.users = []

    def save(self, user):
        self.users.append(user)


class FakeNotifier:
    def __init__(self):
        self.messages = []

    def send(self, user):
        self.messages.append(
            "Зареєстровано: " + user.name
        )


if __name__ == "__main__":
    repository = InMemoryRepository()
    notifier = FakeNotifier()

    validators = [
        NameValidator(),
        EmailValidator()
    ]

    service = RegistrationService(
        validators,
        repository,
        notifier
    )

    user = User("Artem", "artem@example.com")

    service.register(user)

    print("Користувачів:", len(repository.users))
    print("Повідомлення:", notifier.messages)

