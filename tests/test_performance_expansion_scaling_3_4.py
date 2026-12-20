import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_scaling_3_4(self):
        r = simulate({'workers': 3, 'max_workers': 4, 'capacity': 10, 'traffic': 200, 'ticks': 15, 'autoscale': True, 'db_capacity': 1000, 'queue_limit': 5000})
        self.assertEqual([t['workers'] for t in r['timeline']], [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4])
        self.assertEqual(r['worker_ticks'], 60)
        self.assertEqual(r['timeline'][-1]['workers'], 4)

