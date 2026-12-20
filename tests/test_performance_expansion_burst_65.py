import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_65(self):
        r = simulate({'traffic': 65, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [65, 65, 65, 65, 195, 195, 195, 65, 65, 65, 65, 65, 65, 65, 195, 195, 195, 65, 65, 65])
        self.assertEqual(r['total'], 2080)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

