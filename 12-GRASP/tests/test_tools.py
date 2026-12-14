from project.task_12_5.calendar_tools import Calendar
from project.task_12_5.stats import Stats
from project.task_12_5.text_tools import TextTools


def test_stats():
    assert Stats().average([1, 2, 6]) == 3
    assert Stats().median([1, 2, 6]) == 2


def test_text_tools():
    assert TextTools().slugify("Hello, OOP World!") == "hello-oop-world"
    assert TextTools().word_count(" one  two ") == 2


def test_calendar():
    assert Calendar().is_leap(2024)
    assert Calendar().days_in_month(2026, 2) == 28
