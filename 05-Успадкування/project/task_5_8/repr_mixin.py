class ReprMixin:
    """Builds __repr__ from the attributes of an object."""

    def __repr__(self) -> str:
        attributes = ", ".join(
            f"{name}={value!r}" for name, value in vars(self).items())

        return f"{type(self).__name__}({attributes})"
