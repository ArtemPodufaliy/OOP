class Vehicle:
    """Base vehicle with a brand and a speed."""

    def __init__(self, brand: str, speed: float):
        if speed < 0:
            raise ValueError("Speed can't be negative.")

        self.brand = brand
        self.speed = speed

    def wheels(self) -> int:
        return 0

    def describe(self) -> str:
        return f"{self.brand}, {self.speed} km/h, {self.wheels()} wheels"
