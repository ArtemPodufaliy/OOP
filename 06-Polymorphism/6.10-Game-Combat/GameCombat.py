
"""Приклад поліморфізму на персонажах гри."""


class Character:
    """Базовий клас ігрового персонажа."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Потрібно вказати ім'я персонажа")

        self.name = name.strip()

    def attack(self):
        """Повертає кількість шкоди від атаки."""
        raise NotImplementedError


class Warrior(Character):
    """Воїн із постійною силою атаки."""

    def __init__(self, name, damage):
        super().__init__(name)

        if not isinstance(damage, (int, float)) or isinstance(damage, bool) or damage <= 0:
            raise ValueError("Шкода повинна бути більшою за нуль")

        self.damage = damage

    def attack(self):
        return self.damage


class Mage(Character):
    """Маг, який використовує ману для сильних атак."""

    def __init__(self, name, damage, mana, mana_cost):
        super().__init__(name)

        if not isinstance(damage, (int, float)) or isinstance(damage, bool) or damage <= 0:
            raise ValueError("Шкода повинна бути більшою за нуль")

        if not isinstance(mana, int) or isinstance(mana, bool) or mana < 0:
            raise ValueError("Мана повинна бути невід'ємним цілим числом")

        if not isinstance(mana_cost, int) or isinstance(mana_cost, bool) or mana_cost <= 0:
            raise ValueError("Вартість мани повинна бути більшою за нуль")

        self.damage = damage
        self.mana = mana
        self.mana_cost = mana_cost

    def attack(self):
        # Якщо мани достатньо, маг завдає повної шкоди
        if self.mana >= self.mana_cost:
            self.mana -= self.mana_cost
            return self.damage

        # Без мани атака слабша
        return self.damage * 0.2


class Archer(Character):
    """Лучник, влучання якого залежить від результату кубика."""

    def __init__(self, name, damage, dice):
        super().__init__(name)

        if not isinstance(damage, (int, float)) or isinstance(damage, bool) or damage <= 0:
            raise ValueError("Шкода повинна бути більшою за нуль")

        if not callable(dice):
            raise ValueError("Потрібно передати функцію кубика")

        self.damage = damage
        self.dice = dice

    def attack(self):
        # Влучання відбувається, якщо кубик показав 4, 5 або 6
        result = self.dice()

        if not isinstance(result, int) or isinstance(result, bool) or not 1 <= result <= 6:
            raise ValueError("Кубик повинен повертати число від 1 до 6")

        if result >= 4:
            return self.damage

        return 0


def battle(team, hp):
    """Повертає кількість раундів для перемоги команди."""
    if not isinstance(hp, (int, float)) or isinstance(hp, bool) or hp < 0:
        raise ValueError("Здоров'я ворога не може бути від'ємним")

    if not team and hp > 0:
        raise ValueError("Команда не може бути порожньою")

    if not all(isinstance(character, Character) for character in team):
        raise ValueError("У команді можуть бути тільки персонажі")

    if hp == 0:
        return 0

    rounds = 0

    while hp > 0:
        rounds += 1
        round_damage = 0

        # Кожен персонаж атакує по черзі
        for character in team:
            damage = character.attack()
            hp -= damage
            round_damage += damage

            if hp <= 0:
                break

        # Захист від нескінченного циклу, якщо ніхто не завдає шкоди
        if round_damage == 0:
            raise ValueError("Команда не змогла завдати шкоди")

    return rounds


if __name__ == "__main__":
    team = [
        Warrior("Воїн", 30),
        Mage("Маг", 50, 10, 3),
        Archer("Лучник", 25, lambda: 5)
    ]

    print("Кількість раундів:", battle(team, 200))

