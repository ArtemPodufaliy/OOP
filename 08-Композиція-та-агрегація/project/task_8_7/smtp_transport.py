import smtplib
from email.message import EmailMessage

from project.task_8_7.transport import Transport


class SmtpTransport(Transport):
    """SMTP delivery that is passed to Notifier (aggregation)."""

    def __init__(self, host: str, sender: str):
        self.host = host
        self.sender = sender

    def send(self, to: str, text: str):
        message = EmailMessage()
        message["From"] = self.sender
        message["To"] = to
        message.set_content(text)

        with smtplib.SMTP(self.host) as server:
            server.send_message(message)
