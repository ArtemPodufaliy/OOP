
import unittest

from task_10_6 import SortedList


class TestSortedList(unittest.TestCase):

    def setUp(self):
        self.values = SortedList()

    def test_add_and_sort(self):
        self.values.add(5)
        self.values.add(2)
        self.values.add(8)

        self.assertEqual(list(self.values), [2, 5, 8])

    def test_remove(self):
        self.values.add(4)
        self.values.add(2)
        self.values.remove(4)

        self.assertEqual(list(self.values), [2])

    def test_length(self):
        self.values.add(10)
        self.values.add(20)

        self.assertEqual(len(self.values), 2)

    def test_get_item(self):
        self.values.add(7)
        self.values.add(3)

        self.assertEqual(self.values[0], 3)

    def test_contains(self):
        self.values.add(15)
        self.assertIn(15, self.values)


if __name__ == "__main__":
    unittest.main()
