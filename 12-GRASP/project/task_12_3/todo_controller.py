from project.task_12_3.todo_list import TodoList


class TodoController:
    """Controller: receives commands from UI and calls the model."""

    def __init__(self, todo_list: TodoList):
        """Create a controller."""
        self._todo_list = todo_list

    def handle(self, command: str) -> str:
        """Execute a command and return a text answer."""
        name, _, argument = command.strip().partition(" ")

        try:
            return self._execute(name, argument)
        except ValueError as error:
            return f"Error: {error}"

    def _execute(self, name: str, argument: str) -> str:
        """Choose an action by the command name."""
        if name == "add":
            self._todo_list.add(argument)
            return "Added"

        if name == "done":
            self._todo_list.complete(int(argument))
            return "Done"

        if name == "list":
            return self._show()

        return "Unknown command"

    def _show(self) -> str:
        """Return tasks as text."""
        rows = [f"{number}. [{'x' if is_done else ' '}] {text}"
                for number, (text, is_done)
                in enumerate(self._todo_list.tasks(), start=1)]

        return "\n".join(rows) or "No tasks"
