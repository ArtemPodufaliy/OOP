from project.task_5_7.mover import Mover


class Swimmer(Mover):
    """Mover that can swim."""

    def move(self) -> list[str]:
        return ["swim", *super().move()]
