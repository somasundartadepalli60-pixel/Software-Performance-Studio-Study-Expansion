import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_30(self):
        r = simulate({'traffic': 30, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [30, 30, 30, 30, 90, 90, 90, 30, 30, 30, 30, 30, 30, 30, 90, 90, 90, 30, 30, 30])
        self.assertEqual(r['total'], 960)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

