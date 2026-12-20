import unittest
import random
from engine import Config, percentile, arrivals, simulate, compare


class PerformanceRegression(unittest.TestCase):
    def test_validation_ticks_boolean(self):
        with self.assertRaises(ValueError):
            Config.parse({'ticks': True})

