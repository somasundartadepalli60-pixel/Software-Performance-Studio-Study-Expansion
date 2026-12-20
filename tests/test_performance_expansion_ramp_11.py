import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_11(self):
        r = simulate({'traffic': 100, 'ticks': 11, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [9, 18, 27, 36, 45, 54, 63, 72, 81, 90, 100])
        self.assertEqual(r['total'], 595)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

