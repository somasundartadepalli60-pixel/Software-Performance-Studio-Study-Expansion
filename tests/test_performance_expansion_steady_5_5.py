import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_steady_5_5(self):
        r = simulate({'traffic': 5, 'ticks': 5, 'workers': 2, 'capacity': 10, 'db_capacity': 100, 'pattern': 'steady'})
        self.assertEqual(r['total'], 25)
        self.assertEqual(r['completed'], 25)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['throughput'], 5)
        self.assertEqual(r['mean_latency'], 1)
        self.assertEqual(r['p95'], 1)

