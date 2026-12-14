from abc import ABC, abstractmethod


class Document(ABC):
    """Base document format."""

    def render(self, elements: list) -> str:
        """Render all elements in this format."""
        return "\n".join(element.render(self) for element in elements)

    @abstractmethod
    def heading(self, text: str) -> str:
        """Format a heading."""

    @abstractmethod
    def paragraph(self, text: str) -> str:
        """Format a paragraph."""

    @abstractmethod
    def bullet_list(self, items: tuple[str, ...]) -> str:
        """Format a list."""
