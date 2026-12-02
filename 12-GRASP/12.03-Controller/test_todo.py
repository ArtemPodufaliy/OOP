"""Тести до завдання 12.3."""

import unittest
from todo import TodoList, TodoController


class TestTodo(unittest.TestCase):

    def test_add_task(self):
        todo = TodoList()
        todo.add("Вивчити Python")
        self.assertEqual(len(todo.tasks()), 1)

    def test_complete_task(self):
        todo = TodoList()
        todo.add("Зробити лабораторну")
        todo.complete(1)
        self.assertTrue(todo.tasks()[0]["done"])

    def test_controller_list(self):
        controller = TodoController(TodoList())
        controller.handle("add Купити хліб")
        self.assertIn("Купити хліб", controller.handle("list"))


if __name__ == "__main__":
    unittest.main()
