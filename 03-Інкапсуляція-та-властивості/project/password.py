import hashlib


class Password:
    """Stores only a hash of the password."""

    MIN_LENGTH = 8

    def __init__(self, password: str):
        """Create from a new password."""
        self.set(password)

    def set(self, new_password: str):
        """Change the password."""
        if len(new_password) < self.MIN_LENGTH:
            raise ValueError("Password is too short.")

        self._hash = self._calculate_hash(new_password)

    def check(self, candidate: str) -> bool:
        """Check whether the candidate matches the password."""
        return self._calculate_hash(candidate) == self._hash

    @staticmethod
    def _calculate_hash(text: str) -> str:
        """Return SHA-256 hash of the text."""
        return hashlib.sha256(text.encode()).hexdigest()
