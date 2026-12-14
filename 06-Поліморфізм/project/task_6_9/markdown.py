from project.task_6_9.document import Document


class Markdown(Document):
    """Document in Markdown."""

    def heading(self, text: str) -> str:
        """Markdown heading."""
        return f"# {text}"

    def paragraph(self, text: str) -> str:
        """Paragraph followed by an empty line."""
        return f"{text}\n"

    def bullet_list(self, items: tuple[str, ...]) -> str:
        """Markdown list."""
        return "\n".join(f"- {item}" for item in items)
