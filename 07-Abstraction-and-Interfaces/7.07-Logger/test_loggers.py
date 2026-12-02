
"""Тести для логерів та сервісу."""
import io
import unittest
from loggers import Logger, ListLogger, StreamLogger, NullLogger, OrderService


class TestLoggers(unittest.TestCase):
    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            Logger()

    def test_successful_order(self):
        logger = ListLogger()
        result = OrderService(logger).place_order(1, 100)
        self.assertEqual(result["amount"], 100)
        self.assertEqual(logger.messages[0][0], "INFO")

    def test_failed_order_logged(self):
        logger = ListLogger()
        with self.assertRaises(ValueError):
            OrderService(logger).place_order(2, 0)
        self.assertEqual(logger.messages[0][0], "ERROR")

    def test_stream_and_null_logger(self):
        stream = io.StringIO()
        StreamLogger(stream).log("INFO", "тест")
        self.assertIn("[INFO] тест", stream.getvalue())
        NullLogger().log("INFO", "нічого")


if __name__ == "__main__":
    unittest.main()
