import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_database_2_15(self):
        r = simulate({'workers': 4, 'capacity': 20, 'traffic': 30, 'db_capacity': 2, 'ticks': 15, 'queue_limit': 5000, 'cache': 0})
        self.assertEqual(r['completed'], 30)
        self.assertEqual(r['database'], 100)
        self.assertEqual(r['pending'], 420)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['cache_hits'], 0)

