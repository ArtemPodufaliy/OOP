from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """New user."""

    email: str
    password: str
