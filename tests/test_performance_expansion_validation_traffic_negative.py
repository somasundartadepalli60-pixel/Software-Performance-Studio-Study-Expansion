import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_validation_traffic_negative(self):
        with self.assertRaises(ValueError):
            Config.parse({'traffic': -1})

