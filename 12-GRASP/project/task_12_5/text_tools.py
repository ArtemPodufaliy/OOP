import re


class TextTools:
    """High Cohesion: processes text."""

    def slugify(self, text: str) -> str:
        """Turn a title into a part of URL."""
        words = re.findall(r"\w+", text.lower())

        return "-".join(words)

    def word_count(self, text: str) -> int:
        """Return number of words."""
        return len(text.split())
