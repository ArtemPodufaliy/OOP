
class Book:
    """Клас для роботи з книгою."""

    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 0

    # Читання сторінок
    def read(self, n):
        if n < 0:
            raise ValueError("Кількість сторінок не може бути від'ємною")

        self.current_page += n

        # Не дозволяємо перейти за останню сторінку
        if self.current_page > self.pages:
            self.current_page = self.pages

    # Відсоток прочитаного
    def progress(self):
        return self.current_page / self.pages * 100

    # Перевірка завершення книги
    def is_finished(self):
        return self.current_page == self.pages


# Створення трьох книг
b1 = Book("Кобзар", "Шевченко", 200)
b2 = Book("Лісова пісня", "Українка", 120)
b3 = Book("Захар Беркут", "Франко", 180)

b1.read(50)
b2.read(120)

print("Прогрес b1:", b1.progress(), "%")
print("Чи прочитана b2:", b2.is_finished())
print("Поточна сторінка b3:", b3.current_page)
