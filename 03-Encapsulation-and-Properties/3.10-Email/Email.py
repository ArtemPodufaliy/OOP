
"""Клас для роботи з електронною адресою."""


class Email:
    """Зберігає та перевіряє електронну адресу."""

    def __init__(self, address):
        """Створює об'єкт електронної пошти."""
        self.address = address

    @property
    def address(self):
        """Повертає повну адресу."""
        return self._address

    @address.setter
    def address(self, value):
        """Перевіряє та встановлює адресу."""
        if not isinstance(value, str) or value.count("@") != 1:
            raise ValueError("Некоректна електронна адреса")

        user, domain = value.split("@")

        # Перевіряємо обидві частини адреси
        if not user or not domain:
            raise ValueError("Адреса має бути заповнена")

        if "." not in domain:
            raise ValueError("У домені повинна бути крапка")

        if domain.startswith(".") or domain.endswith("."):
            raise ValueError("Некоректний домен")

        self._address = value

    @property
    def user(self):
        """Повертає ім'я користувача."""
        return self._address.split("@")[0]

    @property
    def domain(self):
        """Повертає домен."""
        return self._address.split("@")[1]


if __name__ == "__main__":
    email1 = Email("ivan@gmail.com")
    email2 = Email("olena@example.com")
    email3 = Email("petro@ukr.net")

    print(email1.address)
    print("Користувач:", email1.user)
    print("Домен:", email1.domain)

    print(email2.address)
    print(email3.address)

    email1.address = "ivan@outlook.com"
    print("Нова адреса:", email1.address)

