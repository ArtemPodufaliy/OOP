
import unittest
from stack import Stack


class TestStack(unittest.TestCase):
    def test_push_pop(self):
        stack = Stack()
        stack.push(10)
        stack.push(20)

        self.assertEqual(stack.pop(), 20)
        self.assertEqual(stack.pop(), 10)

    def test_peek_does_not_remove(self):
        stack = Stack()
        stack.push("A")

        self.assertEqual(stack.peek(), "A")
        self.assertEqual(stack.size(), 1)

    def test_empty_stack(self):
        stack = Stack()

        with self.assertRaises(IndexError):
            stack.pop()

        with self.assertRaises(IndexError):
            stack.peek()

    def test_no_list_methods(self):
        stack = Stack()

        self.assertFalse(hasattr(stack, "append"))
        self.assertFalse(hasattr(stack, "sort"))


if __name__ == "__main__":
    unittest.main()
