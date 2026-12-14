from project.task_5_9.stack import Stack
from project.task_5_9.stack_overflow_error import StackOverflowError


class LimitedStack(Stack):
    """Stack with a maximum size."""

    def __init__(self, max_size: int):
        super().__init__()

        if max_size <= 0:
            raise ValueError("Max size must be positive.")

        self.max_size = max_size

    def push(self, item):
        if self.size() >= self.max_size:
            raise StackOverflowError("Stack is full.")

        super().push(item)
