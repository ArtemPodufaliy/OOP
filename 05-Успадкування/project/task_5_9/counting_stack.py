from project.task_5_9.stack import Stack


class CountingStack(Stack):
    """Stack that counts push() calls."""

    def __init__(self):
        super().__init__()
        self.push_count = 0

    def push(self, item):
        super().push(item)
        self.push_count += 1
