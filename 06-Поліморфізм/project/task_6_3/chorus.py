def chorus(objs: list) -> list[str]:
    """Collect quotes from objects that have quote()."""
    return [obj.quote() for obj in objs if hasattr(obj, "quote")]
