from functools import singledispatch


@singledispatch
def describe(x) -> str:
    """Describe a value of any other type."""
    return f"Unknown object: {x}"


@describe.register
def _(x: int) -> str:
    """Describe an integer."""
    return f"Integer {x}"


@describe.register
def _(x: float) -> str:
    """Describe a float."""
    return f"Float {x}"


@describe.register
def _(x: str) -> str:
    """Describe a string."""
    return f"String of length {len(x)}"


@describe.register
def _(x: list) -> str:
    """Describe a list."""
    return f"List with {len(x)} items"


@describe.register
def _(x: dict) -> str:
    """Describe a dictionary."""
    return f"Dictionary with {len(x)} keys"
