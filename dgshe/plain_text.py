from project.task_6_9.document import Document


class PlainText(Document):
    """Document without markup."""

    def heading(self, text: str) -> str:
        """Heading in capital letters."""
        return text.upper()

    def paragraph(self, text: str) -> str:
        """Paragraph as it is."""
        return text

    def bullet_list(self, items: tuple[str, ...]) -> str:
        """Every item on a new line."""
        return "\n".join(f"* {item}" for item in items)
