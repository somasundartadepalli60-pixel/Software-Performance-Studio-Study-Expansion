import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_comparison_25(self):
        config = {'traffic': 25, 'ticks': 10, 'workers': 3, 'capacity': 10, 'db_capacity': 20}
        r = compare(config)
        self.assertEqual(set(r), {'Baseline', 'Caching', 'More workers', 'Database tuning', 'Autoscaling'})
        self.assertEqual(r['Baseline'], simulate(config))
        self.assertEqual(r['Caching']['config']['cache'], 60)
        self.assertEqual(r['More workers']['config']['workers'], 6)
        self.assertEqual(r['Database tuning']['config']['db_capacity'], 40)
        self.assertTrue(r['Autoscaling']['config']['autoscale'])

