import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_percentile_2_75(self):
        values = [2, 1]
        self.assertEqual(percentile(values, 0.75), 2)
        self.assertEqual(values, [2, 1])

