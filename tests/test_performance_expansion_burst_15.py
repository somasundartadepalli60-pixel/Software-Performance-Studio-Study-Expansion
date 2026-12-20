import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_15(self):
        r = simulate({'traffic': 15, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [15, 15, 15, 15, 45, 45, 45, 15, 15, 15, 15, 15, 15, 15, 45, 45, 45, 15, 15, 15])
        self.assertEqual(r['total'], 480)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

