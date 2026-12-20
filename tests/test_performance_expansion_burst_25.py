import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_25(self):
        r = simulate({'traffic': 25, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [25, 25, 25, 25, 75, 75, 75, 25, 25, 25, 25, 25, 25, 25, 75, 75, 75, 25, 25, 25])
        self.assertEqual(r['total'], 800)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

