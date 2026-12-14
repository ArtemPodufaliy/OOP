from project.task_11_7.interfaces import FaxSender, Printer, Scanner


class MultiFunction(Printer, Scanner, FaxSender):
    """Device that prints, scans and sends faxes."""

    def print(self, document: str) -> str:
        return f"Printing: {document}"

    def scan(self) -> str:
        return "Scanned document"

    def fax(self, document: str, number: str) -> str:
        return f"Fax to {number}: {document}"
