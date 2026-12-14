from project.task_6_5.text_formatter import TextFormatter


class ReverseFormatter(TextFormatter):
    """Reverses the text."""

    def format(self, s: str) -> str:
        """Return formatted string."""
        return s[::-1]
