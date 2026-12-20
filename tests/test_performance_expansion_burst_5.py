import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_5(self):
        r = simulate({'traffic': 5, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [5, 5, 5, 5, 15, 15, 15, 5, 5, 5, 5, 5, 5, 5, 15, 15, 15, 5, 5, 5])
        self.assertEqual(r['total'], 160)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

