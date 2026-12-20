import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_10(self):
        r = simulate({'traffic': 10, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [10, 10, 10, 10, 30, 30, 30, 10, 10, 10, 10, 10, 10, 10, 30, 30, 30, 10, 10, 10])
        self.assertEqual(r['total'], 320)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

