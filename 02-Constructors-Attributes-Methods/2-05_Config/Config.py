

"""Клас для зберігання налаштувань."""


class Config:
    """Зберігає налаштування програми."""

    defaults = {
        "language": "uk",
        "theme": "light",
        "font_size": 14
    }

    def __init__(self, settings=None):
        """Створює об'єкт налаштувань."""
        if settings is None:
            settings = {}

        if not isinstance(settings, dict):
            raise ValueError("Налаштування повинні бути словником")

        self.settings = settings.copy()

    def get(self, key):
        """Повертає значення налаштування."""
        return self.settings.get(key, self.defaults.get(key))

    def set(self, key, value):
        """Змінює налаштування поточного об'єкта."""
        self.settings[key] = value


if __name__ == "__main__":
    config1 = Config({"theme": "dark"})
    config2 = Config({"language": "en"})
    config3 = Config()

    print(config1.get("theme"))
    print(config2.get("language"))
    print(config3.get("font_size"))

    config1.set("theme", "blue")

    print("Перша конфігурація:", config1.get("theme"))
    print("Друга конфігурація:", config2.get("theme"))
