
"""Система плагінів."""
from abc import ABC, abstractmethod


class Plugin(ABC):
    """Базовий клас плагіна."""

    @property
    @abstractmethod
    def name(self):
        pass

    @abstractmethod
    def run(self, data):
        pass


class UpperPlugin(Plugin):
    """Перетворює текст на великі літери."""

    @property
    def name(self):
        return "upper"

    def run(self, data):
        if not isinstance(data, str):
            raise TypeError("Плагін очікує рядок")
        return data.upper()


class ExclamationPlugin(Plugin):
    """Додає знак оклику."""

    @property
    def name(self):
        return "exclamation"

    def run(self, data):
        if not isinstance(data, str):
            raise TypeError("Плагін очікує рядок")
        return data + "!"


class PluginManager:
    """Реєструє класи плагінів та запускає їх."""

    def __init__(self):
        self._plugins = []

    def register(self, cls):
        if not isinstance(cls, type) or not issubclass(cls, Plugin) or cls is Plugin:
            raise TypeError("Потрібно передати підклас Plugin")
        self._plugins.append(cls())

    def run_all(self, data):
        # Плагіни виконуються по черзі
        for plugin in self._plugins:
            data = plugin.run(data)
        return data


if __name__ == "__main__":
    manager = PluginManager()
    manager.register(UpperPlugin)
    manager.register(ExclamationPlugin)
    print(manager.run_all("привіт"))

