from project.task_11_7.interfaces import Printer


class OldPrinter(Printer):
    """Printer that can only print."""

    def print(self, document: str) -> str:
        return f"Printing: {document}"
