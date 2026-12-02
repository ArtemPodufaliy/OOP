
class Point:
    """Клас для роботи з точкою на площині."""

    def __init__(self, x, y):
        self.x = x  # Координата X
        self.y = y  # Координата Y

    # Обчислення відстані до іншої точки
    def distance_to(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        return (dx ** 2 + dy ** 2) ** 0.5

    # Переміщення точки
    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    # Перевірка початку координат
    def is_origin(self):
        return self.x == 0 and self.y == 0


# Створення трьох точок
p1 = Point(0, 0)
p2 = Point(3, 4)
p3 = Point(5, 6)

print("Відстань:", p1.distance_to(p2))

p2.move(2, 1)

print("Нові координати p2:", p2.x, p2.y)
print("Чи є p1 початком координат:", p1.is_origin())
print("Координати p3:", p3.x, p3.y)
