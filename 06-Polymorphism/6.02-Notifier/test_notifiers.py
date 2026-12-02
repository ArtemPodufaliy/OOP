
"""Тести для системи сповіщень."""

import unittest

from notifiers import Notifier, EmailNotifier, SmsNotifier, PushNotifier
from notifiers import broadcast


class TestNotifiers(unittest.TestCase):

    def test_email(self):
        notifier = EmailNotifier()

        result = notifier.send("test@mail.com", "Привіт")

        self.assertEqual(result, "Email для test@mail.com: Привіт")

    def test_sms_length(self):
        notifier = SmsNotifier()

        result = notifier.send("12345", "Це дуже довге повідомлення")

        self.assertEqual(result, "SMS для 12345: Це дуже довге пов")

    def test_push(self):
        notifier = PushNotifier()

        self.assertEqual(
            notifier.send("user1", "Готово"),
            "Push для user1: Готово"
        )

    def test_broadcast(self):
        services = [EmailNotifier(), SmsNotifier(), PushNotifier()]

        result = broadcast(services, "user1", "Привіт")

        self.assertEqual(len(result), 3)

    def test_empty_list(self):
        self.assertEqual(broadcast([], "user1", "Привіт"), [])

    def test_inheritance(self):
        self.assertIsInstance(EmailNotifier(), Notifier)


if __name__ == "__main__":
    unittest.main()
