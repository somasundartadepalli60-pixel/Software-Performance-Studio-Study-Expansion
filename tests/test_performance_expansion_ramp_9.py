import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_9(self):
        r = simulate({'traffic': 100, 'ticks': 9, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [11, 22, 33, 44, 55, 66, 77, 88, 100])
        self.assertEqual(r['total'], 496)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

