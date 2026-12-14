from abc import ABC, abstractmethod


class Printer(ABC):
    """Can print documents."""

    @abstractmethod
    def print(self, document: str) -> str:
        pass


class Scanner(ABC):
    """Can scan documents."""

    @abstractmethod
    def scan(self) -> str:
        pass


class FaxSender(ABC):
    """Can send faxes."""

    @abstractmethod
    def fax(self, document: str, number: str) -> str:
        pass
