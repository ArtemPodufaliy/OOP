"""Тести до завдання 12.7."""

import unittest
from invoice import Invoice, InvoiceRepository


class TestInvoice(unittest.TestCase):

    def test_save_invoice(self):
        repository = InvoiceRepository()
        invoice = Invoice("001", 500)
        repository.save(invoice)
        self.assertEqual(repository.find("001"), invoice)

    def test_total_amount(self):
        repository = InvoiceRepository()
        repository.save(Invoice("001", 200))
        repository.save(Invoice("002", 300))
        self.assertEqual(repository.total_amount(), 500)

    def test_replace_invoice(self):
        repository = InvoiceRepository()
        repository.save(Invoice("001", 200))
        repository.save(Invoice("001", 400))
        self.assertEqual(repository.total_amount(), 400)


if __name__ == "__main__":
    unittest.main()
