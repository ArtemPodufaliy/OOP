class Entity:
    """Game object made of components (composition)."""

    def __init__(self, name: str, components: list):
        self.name = name
        self._components = {type(item): item for item in components}

    def get(self, component_type: type):
        """Return the component or None if there is no such one."""
        return self._components.get(component_type)
