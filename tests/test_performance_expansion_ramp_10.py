import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_10(self):
        r = simulate({'traffic': 100, 'ticks': 10, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
        self.assertEqual(r['total'], 550)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

