from project.task_12_7.invoice import Invoice


class InvoiceRepository:
    """Pure Fabrication: saves invoices, so Invoice doesn't have to."""

    def __init__(self):
        """Create an empty repository."""
        self._invoices: dict[int, Invoice] = {}

    def save(self, invoice: Invoice):
        """Save an invoice or replace one with the same number."""
        self._invoices[invoice.number] = invoice

    def find(self, number: int) -> Invoice | None:
        """Return an invoice or None."""
        return self._invoices.get(number)

    def total_amount(self) -> float:
        """Return sum of all invoices."""
        return sum(invoice.amount for invoice in self._invoices.values())
