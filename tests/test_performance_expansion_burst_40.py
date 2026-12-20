import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_40(self):
        r = simulate({'traffic': 40, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [40, 40, 40, 40, 120, 120, 120, 40, 40, 40, 40, 40, 40, 40, 120, 120, 120, 40, 40, 40])
        self.assertEqual(r['total'], 1280)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

