from project.task_8_7.transport import Transport


class Notifier:
    """Notifier gets a transport from outside (aggregation)."""

    def __init__(self, transport: Transport):
        self._transport = transport

    def notify(self, to: str, text: str):
        if not text:
            raise ValueError("Text can't be empty.")

        self._transport.send(to, text)
