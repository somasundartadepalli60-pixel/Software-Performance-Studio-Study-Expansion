import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_steady_4_10(self):
        r = simulate({'traffic': 4, 'ticks': 10, 'workers': 2, 'capacity': 10, 'db_capacity': 100, 'pattern': 'steady'})
        self.assertEqual(r['total'], 40)
        self.assertEqual(r['completed'], 40)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['throughput'], 4)
        self.assertEqual(r['mean_latency'], 1)
        self.assertEqual(r['p95'], 1)

