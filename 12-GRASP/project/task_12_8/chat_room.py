class ChatRoom:
    """Indirection: users talk through the room, not directly."""

    def __init__(self):
        """Create an empty room."""
        self._users = []

    def add(self, user):
        """Add a user to the room."""
        self._users.append(user)

    def remove(self, user):
        """Remove a user from the room."""
        self._users.remove(user)

    def broadcast(self, sender, text: str):
        """Send the text to everyone except the sender."""
        for user in self._users:
            if user is not sender:
                user.receive(f"{sender.name}: {text}")
