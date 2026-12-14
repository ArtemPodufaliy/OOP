class Engine:
    """Part of a car (composition)."""

    def __init__(self, power: int):
        if power <= 0:
            raise ValueError("Power must be positive.")

        self.power = power
        self.is_running = False

    def start(self):
        self.is_running = True

    def stop(self):
        self.is_running = False
