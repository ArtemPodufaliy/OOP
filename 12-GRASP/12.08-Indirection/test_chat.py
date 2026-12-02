"""Тести до завдання 12.8."""

import unittest
from chat import ChatRoom, ChatUser


class TestChat(unittest.TestCase):

    def test_send_message(self):
        room = ChatRoom()
        user1 = ChatUser("Артем")
        user2 = ChatUser("Іван")

        user1.join(room)
        user2.join(room)
        user1.say("Привіт")

        self.assertEqual(user2.messages()[-1], "Артем: Привіт")

    def test_sender_does_not_receive_message(self):
        room = ChatRoom()
        user1 = ChatUser("Артем")
        user2 = ChatUser("Іван")

        user1.join(room)
        user2.join(room)
        user1.say("Привіт")

        self.assertEqual(len(user1.messages()), 0)

    def test_message_outside_room(self):
        user = ChatUser("Артем")

        with self.assertRaises(RuntimeError):
            user.say("Привіт")


if __name__ == "__main__":
    unittest.main()
