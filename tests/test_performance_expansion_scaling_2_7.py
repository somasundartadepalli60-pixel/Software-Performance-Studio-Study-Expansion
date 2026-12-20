import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_scaling_2_7(self):
        r = simulate({'workers': 2, 'max_workers': 7, 'capacity': 10, 'traffic': 200, 'ticks': 15, 'autoscale': True, 'db_capacity': 1000, 'queue_limit': 5000})
        self.assertEqual([t['workers'] for t in r['timeline']], [3, 4, 5, 6, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7])
        self.assertEqual(r['worker_ticks'], 95)
        self.assertEqual(r['timeline'][-1]['workers'], 7)

