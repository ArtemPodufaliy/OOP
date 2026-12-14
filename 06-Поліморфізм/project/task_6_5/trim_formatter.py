from project.task_6_5.text_formatter import TextFormatter


class TrimFormatter(TextFormatter):
    """Removes spaces around the text."""

    def format(self, s: str) -> str:
        """Return formatted string."""
        return s.strip()
