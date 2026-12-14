from project.task_6_10.character import Character

MAX_ROUNDS = 1000


def battle(team: list[Character], hp: int) -> int:
    """Return number of rounds needed to defeat the enemy."""
    rounds = 0

    while hp > 0:
        if rounds == MAX_ROUNDS:
            raise RuntimeError("The team can't defeat the enemy.")

        hp -= sum(character.attack() for character in team)
        rounds += 1

    return rounds
