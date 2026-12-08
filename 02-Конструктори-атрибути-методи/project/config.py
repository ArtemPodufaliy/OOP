class Config:
    """Settings with default values shared by all objects."""

    defaults = {"theme": "light", "language": "uk"}

    def __init__(self):
        """Create config without own settings."""
        self._settings: dict[str, str] = {}

    def set(self, key: str, value: str):
        """Set a value only for this object."""
        self._settings[key] = value

    def get(self, key: str) -> str:
        """Return own value or the default one."""
        if key in self._settings:
            return self._settings[key]

        return self.defaults[key]
