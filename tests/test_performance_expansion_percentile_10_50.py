import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_percentile_10_50(self):
        values = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        self.assertEqual(percentile(values, 0.5), 5)
        self.assertEqual(values, [10, 9, 8, 7, 6, 5, 4, 3, 2, 1])

