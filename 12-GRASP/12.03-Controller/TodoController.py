"""Завдання 12.3. Принцип Controller."""


class TodoList:
    """Модель зберігає та змінює список завдань."""

    def __init__(self):
        self._tasks = []

    def add(self, text):
        """Додає нове завдання."""
        self._tasks.append({"text": text, "done": False})

    def complete(self, number):
        """Позначає завдання виконаним."""
        if number < 1 or number > len(self._tasks):
            raise ValueError("Неправильний номер завдання")

        self._tasks[number - 1]["done"] = True

    def tasks(self):
        """Повертає копії завдань."""
        return [task.copy() for task in self._tasks]


class TodoController:
    """Controller: приймає команди та керує моделлю."""

    def __init__(self, todo):
        self._todo = todo

    def handle(self, command):
        """Обробляє команду користувача."""
        parts = command.split(" ", 1)
        action = parts[0]

        if action == "add" and len(parts) == 2:
            self._todo.add(parts[1])
            return "Завдання додано"

        if action == "done" and len(parts) == 2:
            try:
                number = int(parts[1])
                self._todo.complete(number)
                return "Завдання виконано"
            except ValueError:
                return "Помилка: неправильний номер"

        if action == "list":
            tasks = self._todo.tasks()
            if not tasks:
                return "Список порожній"

            return "\n".join(
                f"{i + 1}. {task['text']} - "
                f"{'виконано' if task['done'] else 'не виконано'}"
                for i, task in enumerate(tasks)
            )

        return "Невідома команда"


def run_ui(controller, lines):
    """Простий інтерфейс для запуску команд."""
    return [controller.handle(line) for line in lines]


if __name__ == "__main__":
    controller = TodoController(TodoList())

    assert controller.handle("add Купити хліб") == "Завдання додано"
    assert "Купити хліб" in controller.handle("list")
    assert controller.handle("done 1") == "Завдання виконано"

    print("Завдання 12.3 виконано")
