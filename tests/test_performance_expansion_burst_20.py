import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_20(self):
        r = simulate({'traffic': 20, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [20, 20, 20, 20, 60, 60, 60, 20, 20, 20, 20, 20, 20, 20, 60, 60, 60, 20, 20, 20])
        self.assertEqual(r['total'], 640)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

