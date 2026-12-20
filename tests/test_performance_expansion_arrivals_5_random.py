import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_arrivals_5_random(self):
        c = Config.parse({'traffic': 5, 'pattern': 'random', 'ticks': 20})
        rng = random.Random(42)
        values = [arrivals(c, i, rng) for i in range(20)]
        self.assertTrue(all(0 <= n <= 10 for n in values))
        rng2 = random.Random(42)
        self.assertEqual(values, [arrivals(c, i, rng2) for i in range(20)])

