
"""Компонентна модель сутностей."""


class Health:
    """Компонент здоров'я; частина Entity (композиція)."""

    def __init__(self, hp):
        if not isinstance(hp, (int, float)) or isinstance(hp, bool) or hp <= 0:
            raise ValueError("Здоров'я має бути додатним")

        self._hp = hp

    @property
    def hp(self):
        return self._hp

    def damage(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Шкода має бути додатною")

        self._hp = max(0, self._hp - amount)


class Mover:
    """Компонент руху; частина Entity (композиція)."""

    def __init__(self, speed):
        if not isinstance(speed, (int, float)) or isinstance(speed, bool) or speed < 0:
            raise ValueError("Швидкість має бути невід'ємною")

        self.speed = speed

    def move(self):
        return f"Рухається зі швидкістю {self.speed}"


class Attacker:
    """Компонент атаки; частина Entity (композиція)."""

    def __init__(self, damage):
        if not isinstance(damage, (int, float)) or isinstance(damage, bool) or damage <= 0:
            raise ValueError("Сила атаки має бути додатною")

        self.damage = damage


class Entity:
    """Сутність володіє власним набором компонентів (композиція)."""

    def __init__(self, name, health=None, mover=None, attacker=None):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва не може бути порожньою")

        self.name = name
        self._components = {}

        for component in (health, mover, attacker):
            if component is not None:
                self._components[type(component)] = component

    def has(self, component_type):
        return component_type in self._components

    def get(self, component_type):
        if component_type not in self._components:
            raise KeyError(
                f"{self.name} не має компонента {component_type.__name__}"
            )

        return self._components[component_type]


class Orc(Entity):
    """Орк має здоров'я, рух і атаку."""

    def __init__(self):
        super().__init__("Orc", Health(100), Mover(5), Attacker(20))


class Tower(Entity):
    """Вежа має здоров'я та атаку."""

    def __init__(self):
        super().__init__("Tower", Health(200), attacker=Attacker(30))


class Rock(Entity):
    """Камінь має лише здоров'я."""

    def __init__(self):
        super().__init__("Rock", Health(50))


def attack(a, b):
    """Атакує, якщо є Attacker у нападника та Health у цілі."""
    if not isinstance(a, Entity) or not isinstance(b, Entity):
        raise TypeError("Потрібні об'єкти Entity")

    if not a.has(Attacker):
        raise TypeError("Нападник не має компонента Attacker")

    if not b.has(Health):
        raise TypeError("Ціль не має компонента Health")

    damage = a.get(Attacker).damage
    b.get(Health).damage(damage)

    return damage


if __name__ == "__main__":
    orc = Orc()
    tower = Tower()
    rock = Rock()

    attack(orc, tower)
    attack(tower, rock)

    print(tower.get(Health).hp, rock.get(Health).hp)

