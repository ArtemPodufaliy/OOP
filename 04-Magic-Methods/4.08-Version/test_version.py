
"""Тести для класу Version."""

import unittest

from version import Version


class TestVersion(unittest.TestCase):

    def test_numeric_comparison(self):
        self.assertGreater(Version("1.2.10"), Version("1.2.9"))

    def test_equal_versions(self):
        self.assertEqual(Version("1.2"), Version("1.2.0"))

    def test_sorting(self):
        versions = [
            Version("2.0"),
            Version("1.2.10"),
            Version("1.2.9")
        ]

        result = sorted(versions)

        self.assertEqual(
            result,
            [Version("1.2.9"), Version("1.2.10"), Version("2.0")]
        )

    def test_hash(self):
        self.assertEqual(hash(Version("1.2")), hash(Version("1.2.0")))

    def test_invalid_version(self):
        with self.assertRaises(ValueError):
            Version("1.a.2")


if __name__ == "__main__":
    unittest.main()
