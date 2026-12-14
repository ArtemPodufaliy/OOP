class Book:
    """Book exists without a library (aggregation)."""

    def __init__(self, title: str):
        self.title = title
