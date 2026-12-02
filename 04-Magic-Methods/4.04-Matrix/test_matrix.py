
"""Тести для класу Matrix."""

import unittest

from matrix import Matrix


class TestMatrix(unittest.TestCase):

    def test_add(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])

        self.assertEqual(a + b, Matrix([[6, 8], [10, 12]]))

    def test_multiply_by_number(self):
        a = Matrix([[1, 2], [3, 4]])

        self.assertEqual(a * 2, Matrix([[2, 4], [6, 8]]))

    def test_matrix_multiplication(self):
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[2, 0], [1, 2]])

        self.assertEqual(a * b, Matrix([[4, 4], [10, 8]]))

    def test_indexing(self):
        a = Matrix([[1, 2], [3, 4]])

        self.assertEqual(a[0][1], 2)
        self.assertEqual(a[1, 0], 3)

    def test_different_sizes(self):
        a = Matrix([[1, 2]])
        b = Matrix([[1], [2]])

        with self.assertRaises(ValueError):
            a + b

    def test_empty_matrix(self):
        with self.assertRaises(ValueError):
            Matrix([])


if __name__ == "__main__":
    unittest.main()
