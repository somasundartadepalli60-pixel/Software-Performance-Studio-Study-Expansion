import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_scaling_1_5(self):
        r = simulate({'workers': 1, 'max_workers': 5, 'capacity': 10, 'traffic': 200, 'ticks': 15, 'autoscale': True, 'db_capacity': 1000, 'queue_limit': 5000})
        self.assertEqual([t['workers'] for t in r['timeline']], [2, 3, 4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5])
        self.assertEqual(r['worker_ticks'], 69)
        self.assertEqual(r['timeline'][-1]['workers'], 5)

