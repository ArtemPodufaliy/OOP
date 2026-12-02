
"""Приклад поліморфізму без спільного батьківського класу."""


class Duck:
    """Клас качки."""

    def quote(self):
        """Повертає вислів качки."""
        return "Кря-кря!"


class Robot:
    """Клас робота."""

    def quote(self):
        """Повертає фразу робота."""
        return "Система працює."


class Person:
    """Клас людини."""

    def quote(self):
        """Повертає фразу людини."""
        return "Привіт усім!"


class SilentObject:
    """Об'єкт, який не має методу quote."""


def chorus(objs):
    """Збирає вислови об'єктів, які мають метод quote."""
    result = []

    for obj in objs:
        # Перевіряємо наявність потрібного методу
        if callable(getattr(obj, "quote", None)):
            result.append(obj.quote())

    return result


if __name__ == "__main__":
    objects = [Duck(), Robot(), Person(), SilentObject()]

    for phrase in chorus(objects):
        print(phrase)

