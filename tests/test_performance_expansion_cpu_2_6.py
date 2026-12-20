import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_cpu_2_6(self):
        r = simulate({'workers': 2, 'capacity': 10, 'traffic': 6, 'ticks': 10, 'db_capacity': 100})
        self.assertAlmostEqual(r['cpu'], 30.0)
        self.assertEqual(r['worker_ticks'], 20)
        self.assertEqual(r['pending'], 0)

