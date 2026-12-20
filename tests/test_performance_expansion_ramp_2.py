import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_ramp_2(self):
        r = simulate({'traffic': 100, 'ticks': 2, 'pattern': 'ramp', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [50, 100])
        self.assertEqual(r['total'], 150)
        self.assertEqual(r['timeline'][-1]['arrivals'], 100)

