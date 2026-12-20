import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_cache_1_10(self):
        r = simulate({'traffic': 1, 'ticks': 10, 'workers': 4, 'capacity': 10, 'db_capacity': 1, 'cache': 100})
        self.assertEqual(r['completed'], 10)
        self.assertEqual(r['cache_hits'], 10)
        self.assertEqual(r['database'], 0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['dropped'], 0)

