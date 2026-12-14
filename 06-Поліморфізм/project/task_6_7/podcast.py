from project.task_6_7.media import Media


class Podcast(Media):
    """Podcast media file."""

    def play(self) -> str:
        """Play the podcast."""
        return f"Listening to podcast: {self.title}"
