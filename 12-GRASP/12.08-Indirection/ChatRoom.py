"""Завдання 12.8. Принцип Indirection."""


class ChatRoom:
    """Indirection: кімната передає повідомлення між користувачами."""

    def __init__(self):
        self._users = []

    def add(self, user):
        """Додає користувача до кімнати."""
        if user not in self._users:
            self._users.append(user)

    def remove(self, user):
        """Видаляє користувача з кімнати."""
        if user in self._users:
            self._users.remove(user)

    def broadcast(self, sender, message):
        """Передає повідомлення всім, крім відправника."""
        for user in self._users:
            if user is not sender:
                user.receive(sender.name, message)


class ChatUser:
    """Користувач спілкується через кімнату, а не напряму."""

    def __init__(self, name):
        self.name = name
        self._room = None
        self._messages = []

    def join(self, room):
        """Приєднується до кімнати."""
        if self._room is not None:
            self.leave()

        self._room = room
        room.add(self)

    def leave(self):
        """Виходить із кімнати."""
        if self._room is not None:
            self._room.remove(self)
            self._room = None

    def say(self, message):
        """Надсилає повідомлення через кімнату."""
        if self._room is None:
            raise RuntimeError("Користувач не перебуває в кімнаті")

        self._room.broadcast(self, message)

    def receive(self, sender, message):
        """Отримує повідомлення."""
        self._messages.append(f"{sender}: {message}")

    def messages(self):
        """Повертає отримані повідомлення."""
        return list(self._messages)


if __name__ == "__main__":
    room = ChatRoom()
    user1 = ChatUser("Артем")
    user2 = ChatUser("Іван")

    user1.join(room)
    user2.join(room)
    user1.say("Привіт")

    assert user2.messages() == ["Артем: Привіт"]
    assert user1.messages() == []
    user2.leave()

    print("Завдання 12.8 виконано")
