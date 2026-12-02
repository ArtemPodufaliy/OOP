
import unittest

from task_10_5 import even_numbers, squares, chunks


class TestGenerators(unittest.TestCase):

    def test_even_numbers(self):
        self.assertEqual(
            list(even_numbers(1, 8)),
            [2, 4, 6, 8]
        )

    def test_squares(self):
        self.assertEqual(
            list(squares([1, 2, 3, 4])),
            [1, 4, 9, 16]
        )

    def test_chunks(self):
        self.assertEqual(
            list(chunks([1, 2, 3, 4, 5], 2)),
            [[1, 2], [3, 4], [5]]
        )

    def test_empty_list(self):
        self.assertEqual(list(chunks([], 2)), [])

    def test_invalid_chunk_size(self):
        with self.assertRaises(ValueError):
            list(chunks([1, 2, 3], 0))


if __name__ == "__main__":
    unittest.main()
