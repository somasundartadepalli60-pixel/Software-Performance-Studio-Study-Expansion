import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_12(self):
        r = simulate({'traffic': 100, 'ticks': 12, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [8, 16, 25, 33, 41, 50, 58, 66, 75, 83, 91, 100])
        self.assertEqual(r['total'], 646)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

