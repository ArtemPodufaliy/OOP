class TodoList:
    """Information Expert: stores tasks and knows nothing about UI."""

    def __init__(self):
        """Create an empty list."""
        self._tasks: list[tuple[str, bool]] = []

    def add(self, text: str):
        """Add a task."""
        if not text.strip():
            raise ValueError("Task can't be empty.")

        self._tasks.append((text.strip(), False))

    def complete(self, number: int):
        """Mark a task as done. Numbers start from 1."""
        if not 1 <= number <= len(self._tasks):
            raise ValueError("No such task.")

        text, _ = self._tasks[number - 1]
        self._tasks[number - 1] = (text, True)

    def tasks(self) -> tuple[tuple[str, bool], ...]:
        """Return all tasks."""
        return tuple(self._tasks)
