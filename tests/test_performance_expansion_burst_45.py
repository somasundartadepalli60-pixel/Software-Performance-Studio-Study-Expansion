import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_45(self):
        r = simulate({'traffic': 45, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [45, 45, 45, 45, 135, 135, 135, 45, 45, 45, 45, 45, 45, 45, 135, 135, 135, 45, 45, 45])
        self.assertEqual(r['total'], 1440)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

