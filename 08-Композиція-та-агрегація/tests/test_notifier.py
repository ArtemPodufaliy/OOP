import pytest

from project.task_8_7.fake_transport import FakeTransport
from project.task_8_7.notifier import Notifier
from project.task_8_7.transport import Transport


def test_message_gets_to_transport():
    transport = FakeTransport()

    Notifier(transport).notify("ivan@mail.com", "Hi")

    assert transport.messages == (("ivan@mail.com", "Hi"),)


def test_empty_text_fails():
    with pytest.raises(ValueError):
        Notifier(FakeTransport()).notify("ivan@mail.com", "")


def test_cannot_create_transport():
    with pytest.raises(TypeError):
        Transport()
