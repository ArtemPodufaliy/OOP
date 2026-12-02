
import unittest
from computer import Computer


class TestComputer(unittest.TestCase):
    def setUp(self):
        self.pc = Computer(
            ("Intel", "i5", 6000),
            ("Kingston", "16 GB", 1800),
            ("Samsung", "1 TB", 2500)
        )

    def test_total_price(self):
        self.assertEqual(self.pc.total_price(), 10300)

    def test_spec_has_three_parts(self):
        self.assertEqual(len(self.pc.spec()), 3)

    def test_spec_is_read_only(self):
        self.assertIsInstance(self.pc.spec(), tuple)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            Computer(
                ("Intel", "i5", -1),
                ("RAM", "8 GB", 100),
                ("Disk", "1 TB", 200)
            )


if __name__ == "__main__":
    unittest.main()
