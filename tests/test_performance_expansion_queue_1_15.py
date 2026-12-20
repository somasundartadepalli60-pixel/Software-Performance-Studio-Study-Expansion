import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_queue_1_15(self):
        r = simulate({'workers': 1, 'capacity': 5, 'traffic': 20, 'db_capacity': 100, 'queue_limit': 1, 'ticks': 15})
        self.assertEqual(r['completed'], 75)
        self.assertEqual(r['pending'], 1)
        self.assertEqual(r['dropped'], 224)
        self.assertEqual(r['total'], r['completed'] + r['pending'] + r['dropped'])

