import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_6(self):
        r = simulate({'traffic': 100, 'ticks': 6, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [16, 33, 50, 66, 83, 100])
        self.assertEqual(r['total'], 348)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

