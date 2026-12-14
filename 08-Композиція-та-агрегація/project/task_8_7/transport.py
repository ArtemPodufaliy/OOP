from abc import ABC, abstractmethod


class Transport(ABC):
    """Interface of the delivery used by Notifier (aggregation)."""

    @abstractmethod
    def send(self, to: str, text: str):
        pass
