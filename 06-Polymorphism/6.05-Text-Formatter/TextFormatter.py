
"""Форматування тексту різними способами."""


class TextFormatter:
    """Базовий клас для форматування."""

    def format(self, text):
        """Перевіряє текст перед форматуванням."""
        if not isinstance(text, str):
            raise TypeError("Потрібно передати рядок")

        return text


class UpperFormatter(TextFormatter):
    """Перетворює текст на великі літери."""

    def format(self, text):
        text = super().format(text)
        return text.upper()


class ReverseFormatter(TextFormatter):
    """Перевертає текст."""

    def format(self, text):
        text = super().format(text)
        return text[::-1]


class TrimFormatter(TextFormatter):
    """Прибирає зайві пробіли."""

    def format(self, text):
        text = super().format(text)
        return text.strip()


class CensorFormatter(TextFormatter):
    """Замінює задані слова зірочками."""

    def __init__(self, words):
        self.words = words

    def format(self, text):
        text = super().format(text)

        for word in self.words:
            text = text.replace(word, "*" * len(word))

        return text


class Pipeline:
    """Послідовно застосовує кілька форматувальників."""

    def __init__(self, formatters):
        self.formatters = formatters

    def format(self, text):
        # Кожен наступний форматувальник отримує попередній результат
        for formatter in self.formatters:
            text = formatter.format(text)

        return text


if __name__ == "__main__":
    formatters = [
        TrimFormatter(),
        UpperFormatter(),
        ReverseFormatter()
    ]

    pipeline = Pipeline(formatters)

    print(pipeline.format("  Привіт світ  "))

