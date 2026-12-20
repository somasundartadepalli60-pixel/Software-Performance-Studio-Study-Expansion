import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_percentile_5_50(self):
        values = [5, 4, 3, 2, 1]
        self.assertEqual(percentile(values, 0.5), 3)
        self.assertEqual(values, [5, 4, 3, 2, 1])

