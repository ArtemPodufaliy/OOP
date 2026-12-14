from project.task_6_7.media import Media


class MediaQueue:
    """Queue of media files."""

    def __init__(self):
        """Create an empty queue."""
        self._queue: list[Media] = []

    def add(self, media: Media):
        """Add media to the end of the queue."""
        self._queue.append(media)

    def total_duration(self) -> int:
        """Return duration of all media."""
        return sum(media.duration() for media in self._queue)

    def play_all(self) -> list[str]:
        """Play everything in order."""
        return [media.play() for media in self._queue]
