import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_cpu_3_4(self):
        r = simulate({'workers': 3, 'capacity': 10, 'traffic': 4, 'ticks': 10, 'db_capacity': 100})
        self.assertAlmostEqual(r['cpu'], 13.33)
        self.assertEqual(r['worker_ticks'], 30)
        self.assertEqual(r['pending'], 0)

