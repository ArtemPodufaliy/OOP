
"""Виведення однакового документа в різних форматах."""


class Document:
    """Базовий клас для форматування документа."""

    def render(self, elements):
        """Перетворює список елементів у текст."""
        raise NotImplementedError


class PlainText(Document):
    """Звичайний текст без спеціального оформлення."""

    def render(self, elements):
        result = []

        for element in elements:
            kind = element["type"]
            text = element["text"]

            if kind == "heading":
                result.append(text)
            elif kind == "paragraph":
                result.append(text)
            elif kind == "list":
                result.extend(f"- {item}" for item in text)
            else:
                raise ValueError("Невідомий тип елемента")

        return "\n\n".join(result)


class Markdown(Document):
    """Документ у форматі Markdown."""

    def render(self, elements):
        result = []

        for element in elements:
            kind = element["type"]
            text = element["text"]

            if kind == "heading":
                result.append(f"# {text}")
            elif kind == "paragraph":
                result.append(text)
            elif kind == "list":
                result.extend(f"- {item}" for item in text)
            else:
                raise ValueError("Невідомий тип елемента")

        return "\n\n".join(result)


class Html(Document):
    """Документ у форматі HTML."""

    def render(self, elements):
        result = []

        for element in elements:
            kind = element["type"]
            text = element["text"]

            if kind == "heading":
                result.append(f"<h1>{text}</h1>")
            elif kind == "paragraph":
                result.append(f"<p>{text}</p>")
            elif kind == "list":
                items = "".join(f"<li>{item}</li>" for item in text)
                result.append(f"<ul>{items}</ul>")
            else:
                raise ValueError("Невідомий тип елемента")

        return "\n".join(result)


if __name__ == "__main__":
    elements = [
        {"type": "heading", "text": "Мій документ"},
        {"type": "paragraph", "text": "Це приклад тексту."},
        {"type": "list", "text": ["Перший пункт", "Другий пункт"]}
    ]

    documents = [PlainText(), Markdown(), Html()]

    for document in documents:
        print(f"\n{document.__class__.__name__}:")
        print(document.render(elements))

