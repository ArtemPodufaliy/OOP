from project.task_6_5.text_formatter import TextFormatter


class CensorFormatter(TextFormatter):
    """Replaces forbidden words with stars."""

    def __init__(self, words: list[str]):
        """Remember forbidden words."""
        self.words = list(words)

    def format(self, s: str) -> str:
        """Return censored string."""
        for word in self.words:
            s = s.replace(word, "*" * len(word))

        return s
