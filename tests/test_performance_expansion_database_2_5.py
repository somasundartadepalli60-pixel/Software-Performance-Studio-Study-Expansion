import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_database_2_5(self):
        r = simulate({'workers': 4, 'capacity': 20, 'traffic': 30, 'db_capacity': 2, 'ticks': 5, 'queue_limit': 5000, 'cache': 0})
        self.assertEqual(r['completed'], 10)
        self.assertEqual(r['database'], 100)
        self.assertEqual(r['pending'], 140)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['cache_hits'], 0)

