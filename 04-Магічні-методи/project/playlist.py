class Playlist:
    """List of song titles."""

    def __init__(self, songs: list[str] | None = None):
        songs = list(songs or [])

        if not all(isinstance(song, str) and song for song in songs):
            raise ValueError("Song must be a non-empty string.")

        self._songs = songs

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return Playlist(self._songs[index])

        return self._songs[index]

    def __contains__(self, song):
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)

    def __bool__(self):
        return bool(self._songs)

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented

        return Playlist(self._songs + other._songs)

    def __iadd__(self, song):
        if not isinstance(song, str):
            return NotImplemented

        if not song:
            raise ValueError("Song must be a non-empty string.")

        self._songs.append(song)

        return self

    def __eq__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented

        return self._songs == other._songs

    def __str__(self):
        return ", ".join(self._songs)

    def __repr__(self):
        return f"Playlist({self._songs})"
