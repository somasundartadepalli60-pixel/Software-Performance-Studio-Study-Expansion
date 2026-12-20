import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_fixed_6(self):
        r = simulate({'workers': 6, 'max_workers': 32, 'capacity': 10, 'traffic': 300, 'ticks': 10, 'autoscale': False, 'db_capacity': 1000, 'queue_limit': 5000})
        self.assertTrue(all(t['workers'] == 6 for t in r['timeline']))
        self.assertEqual(r['worker_ticks'], 60)
        self.assertEqual(r['completed'], 600)
        self.assertEqual(r['cpu'], 100)

