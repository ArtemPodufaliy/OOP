
"""Клас для зберігання пароля у вигляді хешу."""

import hashlib


class Password:
    """Зберігає хеш пароля."""

    def __init__(self, password):
        """Створює об'єкт і встановлює пароль."""
        self._hash = None
        self.set(password)

    def set(self, new):
        """Перевіряє та зберігає новий пароль."""
        if not isinstance(new, str) or len(new) < 8:
            raise ValueError("Пароль повинен містити мінімум 8 символів")

        # Зберігаємо хеш замість самого пароля
        self._hash = hashlib.sha256(new.encode()).hexdigest()

    def check(self, candidate):
        """Перевіряє введений пароль."""
        if not isinstance(candidate, str):
            return False

        candidate_hash = hashlib.sha256(candidate.encode()).hexdigest()
        return candidate_hash == self._hash


if __name__ == "__main__":
    password1 = Password("password123")
    password2 = Password("qwerty123")
    password3 = Password("python2026")

    print(password1.check("password123"))
    print(password2.check("12345678"))
    print(password3.check("python2026"))

    password1.set("newpass123")
    print(password1.check("newpass123"))

