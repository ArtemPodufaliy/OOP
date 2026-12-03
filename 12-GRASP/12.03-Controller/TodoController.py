
"""Завдання 12.3. Принцип Controller."""


class TodoList:
    """Модель зберігає список завдань."""

    def __init__(self):
        self._tasks = []

    def add(self, text):
        """Додає завдання."""
        self._tasks.append({"text": text, "done": False})

    def complete(self, number):
        """Позначає завдання виконаним."""
        if number < 1 or number > len(self._tasks):
            raise ValueError("Неправильний номер завдання")

        self._tasks[number - 1]["done"] = True

    def tasks(self):
        """Повертає список завдань."""
        return [task.copy() for task in self._tasks]


class TodoController:
    """Controller обробляє команди користувача."""

    def __init__(self, todo):
        self._todo = todo

    def handle(self, command):
        """Виконує отриману команду."""
        parts = command.split(" ", 1)
        action = parts[0]

        if action == "add" and len(parts) == 2:
            self._todo.add(parts[1])
            return "Завдання додано"

        if action == "done" and len(parts) == 2:
            try:
                self._todo.complete(int(parts[1]))
                return "Завдання виконано"
            except ValueError:
                return "Помилка: неправильний номер"

        if action == "list":
            tasks = self._todo.tasks()

            if not tasks:
                return "Список порожній"

            result = []
            for i, task in enumerate(tasks, start=1):
                status = "виконано" if task["done"] else "не виконано"
                result.append(f"{i}. {task['text']} - {status}")

            return "\n".join(result)

        return "Невідома команда"


def run_ui(controller, commands):
    """Запускає команди та показує відповіді."""
    for command in commands:
        print(f"\nКоманда: {command}")
        print(f"Відповідь: {controller.handle(command)}")


if __name__ == "__main__":
    controller = TodoController(TodoList())

    commands = [
        "add Купити хліб",
        "add Вивчити Python",
        "list",
        "done 1",
        "list",
        "done 5",
        "hello"
    ]

    run_ui(controller, commands)
