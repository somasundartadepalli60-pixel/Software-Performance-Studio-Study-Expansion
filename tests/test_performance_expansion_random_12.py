import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_random_12(self):
        config = {'seed': 12, 'pattern': 'random', 'traffic': 50, 'ticks': 20, 'cache': 30}
        a = simulate(config)
        b = simulate(config)
        self.assertEqual(a, b)
        self.assertTrue(all(0 <= t['arrivals'] <= 100 for t in a['timeline']))

