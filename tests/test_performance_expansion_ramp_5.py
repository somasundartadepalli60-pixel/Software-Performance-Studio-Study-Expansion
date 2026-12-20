import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_5(self):
        r = simulate({'traffic': 100, 'ticks': 5, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [20, 40, 60, 80, 100])
        self.assertEqual(r['total'], 300)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

