import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_invariants_1_steady(self):
        r = simulate({'seed': 1, 'pattern': 'steady', 'traffic': 60, 'ticks': 30, 'workers': 3, 'max_workers': 8, 'autoscale': True, 'cache': 35, 'queue_limit': 100})
        self.assertEqual(r['total'], r['completed'] + r['dropped'] + r['pending'])
        self.assertEqual(r['total'], sum(t['arrivals'] for t in r['timeline']))
        self.assertEqual(r['completed'], sum(t['completed'] for t in r['timeline']))
        self.assertEqual(r['dropped'], sum(t['dropped'] for t in r['timeline']))
        self.assertEqual(r['cache_hits'], sum(t['cache_hits'] for t in r['timeline']))
        self.assertEqual(r['worker_ticks'], sum(t['workers'] for t in r['timeline']))
        self.assertEqual(r['pending'], r['timeline'][-1]['queued'])
        self.assertEqual(r['throughput'], round(r['completed'] / r['config']['ticks'], 2))
        for t in r['timeline']:
            self.assertTrue(0 <= t['cpu'] <= 100)
            self.assertTrue(0 <= t['database'] <= 100)
            self.assertTrue(0 <= t['queued'] <= 100)
            self.assertTrue(3 <= t['workers'] <= 8)
            self.assertTrue(0 <= t['cache_hits'] <= t['completed'])

