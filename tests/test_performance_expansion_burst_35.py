import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_35(self):
        r = simulate({'traffic': 35, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [35, 35, 35, 35, 105, 105, 105, 35, 35, 35, 35, 35, 35, 35, 105, 105, 105, 35, 35, 35])
        self.assertEqual(r['total'], 1120)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

