from project.task_6_5.text_formatter import TextFormatter


class UpperFormatter(TextFormatter):
    """Makes all letters big."""

    def format(self, s: str) -> str:
        """Return formatted string."""
        return s.upper()
