from project.task_8_7.transport import Transport


class FakeTransport(Transport):
    """Fake delivery for tests, passed to Notifier (aggregation)."""

    def __init__(self):
        self._messages: list[tuple[str, str]] = []

    @property
    def messages(self) -> tuple[tuple[str, str], ...]:
        return tuple(self._messages)

    def send(self, to: str, text: str):
        self._messages.append((to, text))
