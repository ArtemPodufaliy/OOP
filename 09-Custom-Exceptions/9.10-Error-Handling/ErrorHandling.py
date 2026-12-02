"""Робота з репозиторієм та сервісним шаром."""


class NotFoundError(Exception):
    """Помилка, якщо запис не знайдено."""


class UserNotFoundError(Exception):
    """Помилка, якщо користувача не знайдено."""

    def __init__(self, user_id):
        """Зберігає ідентифікатор користувача."""
        self.user_id = user_id
        super().__init__(f"Користувача {user_id} не знайдено")


class BatchError(Exception):
    """Помилка пакетної обробки."""

    def __init__(self, errors):
        """Зберігає список усіх помилок."""
        self.errors = errors
        super().__init__("Під час обробки виникли помилки")


class Repository:
    """Сховище користувачів."""

    def __init__(self, data=None):
        """Створює репозиторій."""
        self.data = data if data is not None else {}

    def get(self, user_id):
        """Шукає користувача за ідентифікатором."""
        if user_id not in self.data:
            raise NotFoundError(f"Запис {user_id} відсутній")

        return self.data[user_id]


class UserService:
    """Сервіс для роботи з користувачами."""

    def __init__(self, repository):
        """Отримує репозиторій."""
        self.repository = repository

    def get_user(self, user_id):
        """Отримує користувача та перетворює помилку."""
        try:
            return self.repository.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error


def process_all(items, fn):
    """Обробляє всі елементи та збирає помилки."""

    results = []
    errors = []

    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append(error)

    if errors:
        raise BatchError(errors)

    return results
