from dataclasses import dataclass


@dataclass(frozen=True)
class Heading:
    """Title of a document."""

    text: str

    def render(self, document) -> str:
        """Render itself as a heading."""
        return document.heading(self.text)


@dataclass(frozen=True)
class Paragraph:
    """Paragraph of text."""

    text: str

    def render(self, document) -> str:
        """Render itself as a paragraph."""
        return document.paragraph(self.text)


@dataclass(frozen=True)
class BulletList:
    """List of items."""

    items: tuple[str, ...]

    def render(self, document) -> str:
        """Render itself as a list."""
        return document.bullet_list(self.items)
