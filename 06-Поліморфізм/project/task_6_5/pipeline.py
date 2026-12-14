from project.task_6_5.text_formatter import TextFormatter


class Pipeline:
    """Applies formatters one by one."""

    def __init__(self, formatters: list[TextFormatter]):
        """Create a pipeline."""
        self.formatters = list(formatters)

    def format(self, s: str) -> str:
        """Pass the string through all formatters."""
        for formatter in self.formatters:
            s = formatter.format(s)

        return s
