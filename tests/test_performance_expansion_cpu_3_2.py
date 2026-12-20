import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_cpu_3_2(self):
        r = simulate({'workers': 3, 'capacity': 10, 'traffic': 2, 'ticks': 10, 'db_capacity': 100})
        self.assertAlmostEqual(r['cpu'], 6.67)
        self.assertEqual(r['worker_ticks'], 30)
        self.assertEqual(r['pending'], 0)

