from project.task_6_9.elements import BulletList, Heading, Paragraph
from project.task_6_9.html_document import Html
from project.task_6_9.markdown import Markdown
from project.task_6_9.plain_text import PlainText

ELEMENTS = [Heading("Title"), Paragraph("Text"), BulletList(("a", "b"))]


def test_plain_text():
    assert PlainText().render(ELEMENTS) == "TITLE\nText\n* a\n* b"


def test_markdown():
    assert Markdown().render(ELEMENTS) == "# Title\nText\n\n- a\n- b"


def test_html():
    expected = "<h1>Title</h1>\n<p>Text</p>\n<ul><li>a</li><li>b</li></ul>"

    assert Html().render(ELEMENTS) == expected
