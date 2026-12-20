import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_arrivals_0_burst(self):
        c = Config.parse({'traffic': 0, 'pattern': 'burst', 'ticks': 20})
        rng = random.Random(42)
        values = [arrivals(c, i, rng) for i in range(20)]
        self.assertEqual(values, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0])

