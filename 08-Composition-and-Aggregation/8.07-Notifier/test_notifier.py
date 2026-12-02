
import unittest
from notifier import Transport, SmtpTransport, FakeTransport, Notifier


class TestNotifier(unittest.TestCase):
    def test_abstract_transport(self):
        with self.assertRaises(TypeError):
            Transport()

    def test_fake_transport_receives_message(self):
        fake = FakeTransport()
        Notifier(fake).notify("test@example.com", "Вітаю")

        self.assertEqual(fake.messages, [("test@example.com", "Вітаю")])

    def test_smtp_implementation(self):
        result = SmtpTransport().send("a@example.com", "Тест")

        self.assertIn("відправлено", result)

    def test_invalid_message(self):
        with self.assertRaises(ValueError):
            Notifier(FakeTransport()).notify("a@example.com", "")


if __name__ == "__main__":
    unittest.main()
