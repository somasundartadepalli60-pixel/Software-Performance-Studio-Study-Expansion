import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_7(self):
        r = simulate({'traffic': 100, 'ticks': 7, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [14, 28, 42, 57, 71, 85, 100])
        self.assertEqual(r['total'], 397)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

