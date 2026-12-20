import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_arrivals_10_ramp(self):
        c = Config.parse({'traffic': 10, 'pattern': 'ramp', 'ticks': 20})
        rng = random.Random(42)
        values = [arrivals(c, i, rng) for i in range(20)]
        self.assertEqual(values, [0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10])

