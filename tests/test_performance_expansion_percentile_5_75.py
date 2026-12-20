import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_percentile_5_75(self):
        values = [5, 4, 3, 2, 1]
        self.assertEqual(percentile(values, 0.75), 4)
        self.assertEqual(values, [5, 4, 3, 2, 1])

