from project.task_11_6.rectangle import Rectangle

WIDTH = 5
HEIGHT = 4


def stretch(rect: Rectangle) -> Rectangle:
    return rect.with_width(WIDTH).with_height(HEIGHT)
