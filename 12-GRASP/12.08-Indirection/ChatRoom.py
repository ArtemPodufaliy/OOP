
"""Завдання 12.8. Принцип Indirection."""


class ChatRoom:
    """Indirection: передає повідомлення між користувачами."""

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
        """Передає повідомлення іншим користувачам."""
        for user in self._users:
            if user is not sender:
                user.receive(sender.name, message)

    def users(self):
        """Повертає імена учасників кімнати."""
        return [user.name for user in self._users]


class ChatUser:
    """Користувач спілкується через кімнату."""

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
        """Надсилає повідомлення."""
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
    user3 = ChatUser("Олег")

    print("=== Приєднання до чату ===")

    user1.join(room)
    print("Артем приєднався до кімнати")

    user2.join(room)
    print("Іван приєднався до кімнати")

    user3.join(room)
    print("Олег приєднався до кімнати")

    print("\nУчасники чату:", ", ".join(room.users()))

    print("\n=== Надсилання повідомлень ===")

    user1.say("Привіт усім!")
    print("Артем: Привіт усім!")

    user2.say("Привіт! Як справи?")
    print("Іван: Привіт! Як справи?")

    print("\n=== Отримані повідомлення ===")

    for user in [user1, user2, user3]:
        print(f"\n{user.name}:")
        if user.messages():
            for message in user.messages():
                print("-", message)
        else:
            print("Повідомлень немає")

    print("\n=== Вихід із чату ===")

    user2.leave()
    print("Іван покинув кімнату")
    print("Залишилися:", ", ".join(room.users()))

    print("\n=== Перевірка результатів ===")

    assert user2.messages() == [
        "Артем: Привіт усім!"
    ]
    assert user1.messages() == [
        "Іван: Привіт! Як справи?"
    ]
    assert user3.messages() == [
        "Артем: Привіт усім!",
        "Іван: Привіт! Як справи?"
    ]
    assert "Іван" not in room.users()

    print("Усі перевірки пройдено успішно!")
