
"""Плейлист із поверхневим та глибоким копіюванням."""
from copy import copy, deepcopy


class Song:
    """Пісня існує незалежно від плейлиста (агрегація)."""

    def __init__(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Назва пісні не може бути порожньою")

        self.title = title


class Playlist:
    """Плейлист зберігає посилання на незалежні об'єкти Song (агрегація)."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва плейлиста не може бути порожньою")

        self.name = name
        self._songs = []

    def add(self, song):
        if not isinstance(song, Song):
            raise TypeError("Потрібен об'єкт Song")

        self._songs.append(song)

    def songs(self):
        return tuple(self._songs)

    def shallow_copy(self):
        """Копіює плейлист, але залишає ті самі об'єкти Song."""
        result = Playlist(self.name)
        result._songs = copy(self._songs)
        return result

    def deep_copy(self):
        """Створює незалежні копії пісень."""
        return deepcopy(self)


if __name__ == "__main__":
    playlist = Playlist("Улюблене")
    playlist.add(Song("Пісня 1"))

    shallow = playlist.shallow_copy()
    deep = playlist.deep_copy()

    shallow.songs()[0].title = "Змінена назва"

    print(playlist.songs()[0].title)
    print(deep.songs()[0].title)

