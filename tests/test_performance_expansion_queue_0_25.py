import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_queue_0_25(self):
        r = simulate({'workers': 1, 'capacity': 5, 'traffic': 20, 'db_capacity': 100, 'queue_limit': 0, 'ticks': 25})
        self.assertEqual(r['completed'], 125)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['dropped'], 375)
        self.assertEqual(r['total'], r['completed'] + r['pending'] + r['dropped'])

