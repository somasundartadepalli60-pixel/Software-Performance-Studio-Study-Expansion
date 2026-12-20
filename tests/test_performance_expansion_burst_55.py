import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_burst_55(self):
        r = simulate({'traffic': 55, 'ticks': 20, 'pattern': 'burst', 'workers': 8, 'capacity': 100, 'db_capacity': 1000})
        self.assertEqual([t['arrivals'] for t in r['timeline']], [55, 55, 55, 55, 165, 165, 165, 55, 55, 55, 55, 55, 55, 55, 165, 165, 165, 55, 55, 55])
        self.assertEqual(r['total'], 1760)
        self.assertEqual(r['total'], r['completed'])
        self.assertEqual(r['dropped'], 0)

