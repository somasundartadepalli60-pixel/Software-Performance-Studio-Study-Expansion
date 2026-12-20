import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_cpu_1_10(self):
        r = simulate({'workers': 1, 'capacity': 10, 'traffic': 10, 'ticks': 10, 'db_capacity': 100})
        self.assertAlmostEqual(r['cpu'], 100.0)
        self.assertEqual(r['worker_ticks'], 10)
        self.assertEqual(r['pending'], 0)

