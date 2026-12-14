from html import escape

from project.task_6_9.document import Document


class Html(Document):
    """Document in HTML."""

    def heading(self, text: str) -> str:
        """HTML heading."""
        return f"<h1>{escape(text)}</h1>"

    def paragraph(self, text: str) -> str:
        """HTML paragraph."""
        return f"<p>{escape(text)}</p>"

    def bullet_list(self, items: tuple[str, ...]) -> str:
        """HTML unordered list."""
        rows = "".join(f"<li>{escape(item)}</li>" for item in items)

        return f"<ul>{rows}</ul>"
