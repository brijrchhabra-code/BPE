import unittest

from valuation import getValue
from ytm import getRate


class YieldToMaturityTests(unittest.TestCase):
    def test_recovers_yields_outside_original_range(self):
        for expected_rate in (-0.02, 0.10, 1.5):
            with self.subTest(expected_rate=expected_rate):
                price = getValue(1000, 0.05, expected_rate, 3)
                self.assertAlmostEqual(getRate(1000, 0.05, price, 3), expected_rate, places=9)

    def test_rejects_invalid_bond_inputs(self):
        for args in ((1000, 0.05, 0, 3), (0, 0.05, 100, 3), (1000, -0.01, 100, 3), (1000, 0.05, 100, 0)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                getRate(*args)


if __name__ == "__main__":
    unittest.main()
