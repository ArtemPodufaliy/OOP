from project.task_6_7.media import Media


class Video(Media):
    """Video media file."""

    def play(self) -> str:
        """Play the video."""
        return f"Watching video: {self.title}"
