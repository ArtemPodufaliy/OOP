import re
from functools import total_ordering


@total_ordering
class Version:
    """Version like '1.2.10'."""

    PATTERN = re.compile(r"\d+(\.\d+)*")

    def __init__(self, text: str):
        if not self.PATTERN.fullmatch(text):
            raise ValueError("Incorrect version format.")

        self._parts = tuple(int(part) for part in text.split("."))

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        return self._parts == other._parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        return self._parts < other._parts

    def __hash__(self):
        return hash(self._parts)

    def __str__(self):
        return ".".join(map(str, self._parts))

    def __repr__(self):
        return f"Version('{self}')"
