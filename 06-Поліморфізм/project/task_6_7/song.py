from project.task_6_7.media import Media


class Song(Media):
    """Song media file."""

    def play(self) -> str:
        """Play the song."""
        return f"Playing song: {self.title}"
