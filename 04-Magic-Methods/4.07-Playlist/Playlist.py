
"""Клас для створення списку пісень."""


class Playlist:
    """Зберігає назви пісень у списку."""

    def __init__(self, songs=None):
        if songs is None:
            songs = []

        if not isinstance(songs, (list, tuple)):
            raise ValueError("Пісні потрібно передавати списком")

        for song in songs:
            if not isinstance(song, str) or not song.strip():
                raise ValueError("Назва пісні не може бути порожньою")

        self.songs = list(songs)

    def __str__(self):
        return ", ".join(self.songs)

    def __repr__(self):
        return f"Playlist({self.songs!r})"

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        result = self.songs[index]

        # Зріз повертає новий список відтворення
        if isinstance(index, slice):
            return Playlist(result)

        return result

    def __contains__(self, song):
        return song in self.songs

    def __iter__(self):
        return iter(self.songs)

    def __bool__(self):
        return len(self.songs) > 0

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented

        return Playlist(self.songs + other.songs)

    def __iadd__(self, song):
        # Повертаємо новий об'єкт, старий список не змінюємо
        if not isinstance(song, str) or not song.strip():
            raise ValueError("Назва пісні не може бути порожньою")

        return Playlist(self.songs + [song])


if __name__ == "__main__":
    first = Playlist(["Пісня 1", "Пісня 2"])
    second = Playlist(["Пісня 3"])

    print("Перший список:", first)
    print("Кількість пісень:", len(first))
    print("Об'єднання:", first + second)

    first += "Пісня 4"
    print("Після додавання:", first)

