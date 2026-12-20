import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_50(self):
        r = simulate({'traffic': 50, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [50, 50, 50, 50, 150, 150, 150, 50, 50, 50, 50, 50, 50, 50, 150, 150, 150, 50, 50, 50])
        self.assertEqual(r['total'], 1600)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

