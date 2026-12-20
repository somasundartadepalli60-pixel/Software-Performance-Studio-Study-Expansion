import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_13(self):
        r = simulate({'traffic': 100, 'ticks': 13, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [7, 15, 23, 30, 38, 46, 53, 61, 69, 76, 84, 92, 100])
        self.assertEqual(r['total'], 694)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

