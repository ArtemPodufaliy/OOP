class LightSwitch:
    """Switch that counts how many times it was toggled."""

    def __init__(self, is_on: bool = False):
        self._is_on = is_on
        self._switches = 0

    def toggle(self):
        self._is_on = not self._is_on
        self._switches += 1

    def is_on(self) -> bool:
        return self._is_on

    def switches(self) -> int:
        return self._switches
