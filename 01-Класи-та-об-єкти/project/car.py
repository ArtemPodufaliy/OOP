class Car:
    """Car with a fuel tank. A new car has no fuel."""

    def __init__(self, brand: str, tank_size: float, per_100_km: float):
        if tank_size <= 0 or per_100_km <= 0:
            raise ValueError("Tank size and consumption must be positive.")

        self.brand = brand
        self.tank_size = tank_size
        self.per_100_km = per_100_km
        self.fuel = 0.0

    def refuel(self, liters: float):
        if liters < 0:
            raise ValueError("Liters can't be negative.")

        self.fuel = min(self.fuel + liters, self.tank_size)

    def drive(self, km: float) -> float:
        """Drive and return the distance that was actually covered."""
        if km < 0:
            raise ValueError("Distance can't be negative.")

        distance = min(km, self.range_left())
        used_fuel = distance * self.per_100_km / 100
        self.fuel = max(self.fuel - used_fuel, 0)

        return distance

    def range_left(self) -> float:
        return self.fuel / self.per_100_km * 100
