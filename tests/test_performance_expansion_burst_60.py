import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_60(self):
        r = simulate({'traffic': 60, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [60, 60, 60, 60, 180, 180, 180, 60, 60, 60, 60, 60, 60, 60, 180, 180, 180, 60, 60, 60])
        self.assertEqual(r['total'], 1920)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

