class Book:
    """Book that remembers the current page."""

    def __init__(self, title: str, author: str, pages: int):
        if pages <= 0:
            raise ValueError("Number of pages must be positive.")

        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 0

    def read(self, count: int):
        if count < 0:
            raise ValueError("Pages to read can't be negative.")

        self.current_page = min(self.current_page + count, self.pages)

    def progress(self) -> float:
        return self.current_page / self.pages * 100

    def is_finished(self) -> bool:
        return self.current_page == self.pages
