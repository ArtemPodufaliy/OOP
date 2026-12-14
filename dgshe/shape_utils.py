from project.task_6_1.shape import Shape


def total_area(shapes: list[Shape]) -> float:
    """Return sum of all areas."""
    return sum(shape.area() for shape in shapes)


def largest(shapes: list[Shape]) -> Shape:
    """Return the shape with the biggest area."""
    return max(shapes, key=lambda shape: shape.area())


def sort_by_area(shapes: list[Shape]) -> list[Shape]:
    """Return shapes sorted from the smallest area."""
    return sorted(shapes, key=lambda shape: shape.area())
