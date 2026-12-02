
class Book:
    """Клас для зберігання інформації про книгу."""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 0

    # Читання книги
    def read(self, n):
        self.current_page += n

        if self.current_page > self.pages:
            self.current_page = self.pages

    # Відсоток прочитаного
    def progress(self):
        return self.current_page / self.pages * 100

    # Перевірка завершення читання
    def is_finished(self):
        return self.current_page == self.pages


class Library:
    """Клас бібліотеки для зберігання книг."""

    def __init__(self):
        self.books = []  # Список книг

    # Додавання книги
    def add(self, book):
        self.books.append(book)

    # Пошук книг за автором
    def find(self, author):
        result = []

        for book in self.books:
            if book.author == author:
                result.append(book)

        return result

    # Підрахунок загальної кількості сторінок
    def total_pages(self):
        total = 0

        for book in self.books:
            total += book.pages

        return total

    # Пошук найдовшої книги
    def longest(self):
        if len(self.books) == 0:
            return None

        longest_book = self.books[0]

        for book in self.books:
            if book.pages > longest_book.pages:
                longest_book = book

        return longest_book


# Створення двох бібліотек
library1 = Library()
library2 = Library()

# Створення трьох книг
b1 = Book("Кобзар", "Шевченко", 200)
b2 = Book("Лісова пісня", "Українка", 120)
b3 = Book("Захар Беркут", "Франко", 300)

# Додавання книг
library1.add(b1)
library1.add(b2)
library2.add(b3)

print("Сторінок у library1:", library1.total_pages())

print("Книги Шевченка:")
for book in library1.find("Шевченко"):
    print(book.title)

print("Найдовша книга:", library1.longest().title)
print("Сторінок у library2:", library2.total_pages())
