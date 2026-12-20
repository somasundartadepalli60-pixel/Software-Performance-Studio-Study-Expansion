import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_queue_0_20(self):
        r = simulate({'workers': 1, 'capacity': 5, 'traffic': 20, 'db_capacity': 100, 'queue_limit': 0, 'ticks': 20})
        self.assertEqual(r['completed'], 100)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['dropped'], 300)
        self.assertEqual(r['total'], r['completed'] + r['pending'] + r['dropped'])

