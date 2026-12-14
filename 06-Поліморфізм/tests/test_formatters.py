from project.task_6_5.censor_formatter import CensorFormatter
from project.task_6_5.pipeline import Pipeline
from project.task_6_5.reverse_formatter import ReverseFormatter
from project.task_6_5.trim_formatter import TrimFormatter
from project.task_6_5.upper_formatter import UpperFormatter


def test_censor():
    assert CensorFormatter(["bad"]).format("a bad day") == "a *** day"


def test_pipeline_applies_in_order():
    pipeline = Pipeline(
        [TrimFormatter(), UpperFormatter(), ReverseFormatter()])

    assert pipeline.format(" abc ") == "CBA"


def test_empty_pipeline():
    assert Pipeline([]).format("abc") == "abc"
