import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_3(self):
        r = simulate({'traffic': 100, 'ticks': 3, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [33, 66, 100])
        self.assertEqual(r['total'], 199)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

