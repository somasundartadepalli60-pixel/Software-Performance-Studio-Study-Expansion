import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_queue_1_20(self):
        r = simulate({'workers': 1, 'capacity': 5, 'traffic': 20, 'db_capacity': 100, 'queue_limit': 1, 'ticks': 20})
        self.assertEqual(r['completed'], 100)
        self.assertEqual(r['pending'], 1)
        self.assertEqual(r['dropped'], 299)
        self.assertEqual(r['total'], r['completed'] + r['pending'] + r['dropped'])

