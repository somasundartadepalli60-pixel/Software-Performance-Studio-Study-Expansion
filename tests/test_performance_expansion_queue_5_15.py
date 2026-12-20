import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_queue_5_15(self):
        r = simulate({'workers': 1, 'capacity': 5, 'traffic': 20, 'db_capacity': 100, 'queue_limit': 5, 'ticks': 15})
        self.assertEqual(r['completed'], 75)
        self.assertEqual(r['pending'], 5)
        self.assertEqual(r['dropped'], 220)
        self.assertEqual(r['total'], r['completed'] + r['pending'] + r['dropped'])

