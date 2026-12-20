import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_zero_12(self):
        r = simulate({'traffic': 0, 'ticks': 12})
        self.assertEqual(r['total'], 0)
        self.assertEqual(r['completed'], 0)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['throughput'], 0)
        self.assertEqual(r['cpu'], 0)
        self.assertEqual(r['database'], 0)
        self.assertEqual(r['mean_latency'], 0)
        self.assertEqual(r['p95'], 0)

