from project.task_5_7.mover import Mover


class Flyer(Mover):
    """Mover that can fly."""

    def move(self) -> list[str]:
        return ["fly", *super().move()]
