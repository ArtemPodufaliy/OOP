
import unittest

from registration import (
    User,
    NameValidator,
    EmailValidator,
    RegistrationService
)


class FakeRepository:
    def __init__(self):
        self.users = []

    def save(self, user):
        self.users.append(user)


class FakeNotifier:
    def __init__(self):
        self.messages = []

    def send(self, user):
        self.messages.append(user)


class ExtraValidator:
    """Додаткове правило без зміни сервісу."""

    def validate(self, user):
        return len(user.name) >= 3


class TestRegistration(unittest.TestCase):

    def setUp(self):
        self.repository = FakeRepository()
        self.notifier = FakeNotifier()

        self.service = RegistrationService(
            [NameValidator(), EmailValidator()],
            self.repository,
            self.notifier
        )

    def test_successful_registration(self):
        user = User("Artem", "artem@example.com")

        self.service.register(user)

        self.assertEqual(self.repository.users, [user])
        self.assertEqual(self.notifier.messages, [user])

    def test_invalid_email(self):
        user = User("Artem", "wrong-email")

        with self.assertRaises(ValueError):
            self.service.register(user)

        self.assertEqual(self.repository.users, [])
        self.assertEqual(self.notifier.messages, [])

    def test_empty_name(self):
        user = User("   ", "artem@example.com")

        with self.assertRaises(ValueError):
            self.service.register(user)

    def test_add_new_validator(self):
        service = RegistrationService(
            [
                NameValidator(),
                EmailValidator(),
                ExtraValidator()
            ],
            self.repository,
            self.notifier
        )

        user = User("Al", "al@example.com")

        with self.assertRaises(ValueError):
            service.register(user)

    def test_invalid_data_is_not_saved(self):
        user = User("", "wrong")

        with self.assertRaises(ValueError):
            self.service.register(user)

        self.assertEqual(len(self.repository.users), 0)


if __name__ == "__main__":
    unittest.main()
