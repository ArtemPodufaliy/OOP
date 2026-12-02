
"""Робота з різними видами медіа."""


class Media:
    """Базовий клас медіафайлу."""

    def __init__(self, title, duration):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Потрібно вказати назву")

        if (not isinstance(duration, (int, float))
                or isinstance(duration, bool) or duration < 0):
            raise ValueError("Тривалість не може бути від'ємною")

        self.title = title.strip()
        self._duration = duration

    def play(self):
        """Повертає повідомлення про відтворення."""
        raise NotImplementedError

    def duration(self):
        """Повертає тривалість медіа."""
        return self._duration


class Song(Media):
    """Музична композиція."""

    def play(self):
        return f"Грає пісня: {self.title}"


class Podcast(Media):
    """Аудіоподкаст."""

    def play(self):
        return f"Відтворюється подкаст: {self.title}"


class Video(Media):
    """Відеофайл."""

    def play(self):
        return f"Відтворюється відео: {self.title}"


class MediaQueue:
    """Черга медіафайлів для відтворення."""

    def __init__(self):
        self.items = []

    def add(self, media):
        """Додає медіафайл до черги."""
        if not isinstance(media, Media):
            raise ValueError("Можна додавати тільки об'єкти Media")

        self.items.append(media)

    def total_duration(self):
        """Обчислює загальну тривалість черги."""
        return sum(item.duration() for item in self.items)

    def play_all(self):
        """Відтворює всі медіафайли по черзі."""
        return [item.play() for item in self.items]


if __name__ == "__main__":
    queue = MediaQueue()

    queue.add(Song("Моя пісня", 3.5))
    queue.add(Podcast("Цікава розмова", 25))
    queue.add(Video("Навчальне відео", 10))

    print("Загальна тривалість:", queue.total_duration())

    for message in queue.play_all():
        print(message)

