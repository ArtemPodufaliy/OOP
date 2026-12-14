from project.task_5_7.flyer import Flyer
from project.task_5_7.swimmer import Swimmer
from project.task_5_7.walker import Walker


class Duck(Flyer, Swimmer, Walker):
    """Duck moves in every way of its parents."""
