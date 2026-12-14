class EqMixin:
    """Compares objects by their attributes."""

    def __eq__(self, other) -> bool:
        if type(self) is not type(other):
            return NotImplemented

        return vars(self) == vars(other)
