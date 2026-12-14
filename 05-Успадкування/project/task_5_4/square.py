from project.task_5_4.rectangle import Rectangle


class Square(Rectangle):
    """Rectangle with equal sides."""

    def __init__(self, side: float):
        super().__init__(side, side)
