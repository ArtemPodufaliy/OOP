from project.task_12_3.todo_controller import TodoController


def run_ui(controller: TodoController, lines: list[str]) -> list[str]:
    """Pass lines to the controller and return its answers."""
    return [controller.handle(line) for line in lines]
