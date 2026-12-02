
import unittest
from machine import OldPrinter, MultiFunction, run_print_job


class TestMachine(unittest.TestCase):

    def test_old_printer(self):
        printer = OldPrinter()
        result = run_print_job(printer, "Звіт")

        self.assertEqual(result, "Надруковано: Звіт")

    def test_multifunction_print(self):
        printer = MultiFunction()
        result = run_print_job(printer, "Документ")

        self.assertEqual(result, "Надруковано: Документ")

    def test_scan(self):
        printer = MultiFunction()

        self.assertEqual(
            printer.scan(),
            "Документ відскановано"
        )

    def test_fax(self):
        printer = MultiFunction()
        result = printer.fax("Звіт", "123456")

        self.assertEqual(result, "Факс відправлено на 123456")


if __name__ == "__main__":
    unittest.main()
