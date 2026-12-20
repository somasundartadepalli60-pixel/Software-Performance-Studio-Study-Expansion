import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_fixed_2(self):
        r = simulate({'workers': 2, 'max_workers': 32, 'capacity': 10, 'traffic': 300, 'ticks': 10, 'autoscale': False, 'db_capacity': 1000, 'queue_limit': 5000})
        self.assertTrue(all(t['workers'] == 2 for t in r['timeline']))
        self.assertEqual(r['worker_ticks'], 20)
        self.assertEqual(r['completed'], 200)
        self.assertEqual(r['cpu'], 100)

