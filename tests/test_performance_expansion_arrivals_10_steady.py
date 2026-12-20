import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_arrivals_10_steady(self):
        c = Config.parse({'traffic': 10, 'pattern': 'steady', 'ticks': 20})
        rng = random.Random(42)
        values = [arrivals(c, i, rng) for i in range(20)]
        self.assertEqual(values, [10] * 20)

