class Registry:
    """Remembers every created instance."""

    _instances: list["Registry"] = []

    def __init__(self, name: str):
        """Create an instance and register it."""
        self.name = name
        Registry._instances.append(self)

    @classmethod
    def all(cls) -> list["Registry"]:
        """Return a copy of the instances list."""
        return list(cls._instances)

    @classmethod
    def find(cls, name: str) -> "Registry | None":
        """Return the first instance with the name."""
        for instance in cls._instances:
            if instance.name == name:
                return instance

        return None

    @classmethod
    def clear(cls):
        """Remove all instances from the registry."""
        cls._instances.clear()
