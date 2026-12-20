import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_validation_workers_boolean(self):
        with self.assertRaises(ValueError):
            Config.parse({'workers': False})

