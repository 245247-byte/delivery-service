import unittest
from fee import calculate_fee

class TestCalculateFee(unittest.TestCase):

    def test_standard(self):
        self.assertEqual(calculate_fee("standard", 2), 200)

    def test_express(self):
        self.assertEqual(calculate_fee("express", 2), 400)

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            calculate_fee("unknown", 2)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            calculate_fee("standard", 0)

if __name__ == "__main__":
    unittest.main()
