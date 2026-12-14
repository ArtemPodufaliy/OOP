class Calculator:
    """Adds numbers or joins strings."""

    def add(self, *args):
        """Return sum of numbers or joined strings."""
        if all(isinstance(arg, str) for arg in args) and args:
            return "".join(args)

        return sum(args)
