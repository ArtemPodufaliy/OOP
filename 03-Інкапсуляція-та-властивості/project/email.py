class Email:
    """Validated email address."""

    def __init__(self, address: str):
        """Create an email."""
        self.address = address

    @property
    def address(self) -> str:
        """Full address."""
        return self._address

    @address.setter
    def address(self, value: str):
        """Set a correct address."""
        if not self._is_correct(value):
            raise ValueError("Incorrect email address.")

        self._address = value

    @property
    def user(self) -> str:
        """Part before '@'."""
        return self.address.split("@")[0]

    @property
    def domain(self) -> str:
        """Part after '@'."""
        return self.address.split("@")[1]

    @staticmethod
    def _is_correct(address: str) -> bool:
        """Check one '@', non-empty parts and a dot in domain."""
        if address.count("@") != 1:
            return False

        user, domain = address.split("@")
        labels = domain.split(".")

        return bool(user) and len(labels) > 1 and all(labels)
