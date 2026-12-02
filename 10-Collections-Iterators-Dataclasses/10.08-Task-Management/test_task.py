
import unittest

from task_10_8 import Task, Status, Priority


class TestTask(unittest.TestCase):

    def test_default_values(self):
        task = Task("Вивчити Python")

        self.assertEqual(task.status, Status.NEW)
        self.assertEqual(task.priority, Priority.MEDIUM)

    def test_start_task(self):
        task = Task("Зробити лабораторну")
        task.start()

        self.assertEqual(task.status, Status.IN_PROGRESS)

    def test_complete_task(self):
        task = Task("Написати програму")
        task.complete()

        self.assertEqual(task.status, Status.COMPLETED)

    def test_priority(self):
        task = Task("Важливе завдання", priority=Priority.HIGH)

        self.assertEqual(task.priority, Priority.HIGH)


if __name__ == "__main__":
    unittest.main()
