import copy

from project.task_8_10.song import Song


class Playlist:
    """Playlist holds songs created outside (aggregation)."""

    def __init__(self, songs: list[Song] | None = None):
        self._songs = list(songs or [])

    @property
    def songs(self) -> tuple[Song, ...]:
        return tuple(self._songs)

    def add(self, song: Song):
        self._songs.append(song)

    def shallow_copy(self) -> "Playlist":
        """New list with the same song objects."""
        return Playlist(self._songs)

    def deep_copy(self) -> "Playlist":
        """New list with copies of the songs."""
        return copy.deepcopy(self)
