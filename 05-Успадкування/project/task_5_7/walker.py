from project.task_5_7.mover import Mover


class Walker(Mover):
    """Mover that can walk."""

    def move(self) -> list[str]:
        return ["walk", *super().move()]
