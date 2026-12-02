"""Робота з базою даних через транзакції."""

from copy import deepcopy


class Database:
    """Проста база даних на основі словника."""

    def __init__(self, data=None):
        """Створює базу даних."""
        self.data = data if data is not None else {}


class Transaction:
    """Менеджер контексту для роботи з транзакціями."""

    def __init__(self, db):
        """Отримує об'єкт бази даних."""
        self.db = db
        self.backup = None

    def __enter__(self):
        """Створює копію даних перед змінами."""
        self.backup = deepcopy(self.db.data)
        return self.db

    def __exit__(self, exc_type, exc_value, traceback):
        """Відновлює дані, якщо виникла помилка."""
        if exc_type is not None:
            self.db.data = self.backup

        # False означає, що виняток не поглинається.
        return False

