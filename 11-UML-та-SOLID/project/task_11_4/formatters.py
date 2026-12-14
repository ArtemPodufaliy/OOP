from abc import ABC, abstractmethod

from project.task_11_4.report_data import ReportData


class Formatter(ABC):
    """Turns report data into text."""

    @abstractmethod
    def format(self, data: ReportData) -> str:
        pass


class TextFormatter(Formatter):
    """Readable text."""

    def format(self, data: ReportData) -> str:
        return f"Sum: {data.sum()}\nAverage: {data.avg():.2f}"


class CsvFormatter(Formatter):
    """Comma separated values."""

    def format(self, data: ReportData) -> str:
        return f"sum,avg\n{data.sum()},{data.avg():.2f}"
