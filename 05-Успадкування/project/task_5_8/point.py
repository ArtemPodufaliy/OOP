from project.task_5_8.eq_mixin import EqMixin
from project.task_5_8.repr_mixin import ReprMixin


class Point(ReprMixin, EqMixin):
    """Point on a plane."""

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
