from project.task_12_8.chat_room import ChatRoom


class ChatUser:
    """Indirection: knows only the room, not other users."""

    def __init__(self, name: str):
        """Create a user."""
        self.name = name
        self._room: ChatRoom | None = None
        self._messages: list[str] = []

    @property
    def messages(self) -> tuple[str, ...]:
        """Received messages."""
        return tuple(self._messages)

    def join(self, room: ChatRoom):
        """Enter a room and leave the previous one."""
        self.leave()
        room.add(self)
        self._room = room

    def leave(self):
        """Leave the room."""
        if self._room is not None:
            self._room.remove(self)
            self._room = None

    def say(self, text: str):
        """Send a message to the room."""
        if self._room is None:
            raise RuntimeError("User is not in a room.")

        self._room.broadcast(self, text)

    def receive(self, message: str):
        """Save a received message."""
        self._messages.append(message)
