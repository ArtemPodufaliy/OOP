
import unittest

from task_10_7 import BinarySearchTree


class TestBinarySearchTree(unittest.TestCase):

    def setUp(self):
        self.tree = BinarySearchTree()

    def test_add_values(self):
        for value in [5, 3, 8, 1, 4]:
            self.tree.add(value)

        self.assertEqual(
            self.tree.inorder(),
            [1, 3, 4, 5, 8]
        )

    def test_contains(self):
        self.tree.add(10)
        self.tree.add(5)

        self.assertTrue(self.tree.contains(5))
        self.assertFalse(self.tree.contains(20))

    def test_empty_tree(self):
        self.assertEqual(self.tree.inorder(), [])
        self.assertEqual(self.tree.height(), 0)

    def test_height(self):
        for value in [5, 3, 8]:
            self.tree.add(value)

        self.assertEqual(self.tree.height(), 2)


if __name__ == "__main__":
    unittest.main()
