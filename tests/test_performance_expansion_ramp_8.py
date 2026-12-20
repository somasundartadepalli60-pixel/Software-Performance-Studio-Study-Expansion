import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_8(self):
        r = simulate({'traffic': 100, 'ticks': 8, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [12, 25, 37, 50, 62, 75, 87, 100])
        self.assertEqual(r['total'], 448)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

