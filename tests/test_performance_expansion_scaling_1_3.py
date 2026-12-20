import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_scaling_1_3(self):
        r = simulate({'workers': 1, 'max_workers': 3, 'capacity': 10, 'traffic': 200, 'ticks': 15, 'autoscale': True, 'db_capacity': 1000, 'queue_limit': 5000})
        self.assertEqual([t['workers'] for t in r['timeline']], [2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3])
        self.assertEqual(r['worker_ticks'], 44)
        self.assertEqual(r['timeline'][-1]['workers'], 3)

