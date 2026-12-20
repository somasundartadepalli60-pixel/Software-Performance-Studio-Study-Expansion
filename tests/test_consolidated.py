"""Data-driven regression suite; original source identifiers are stored in the manifest."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from studio_shared.test_loader import register_cases
from engine import Config, simulate, compare, percentile
from engine import simulate
from engine import simulate, compare
import unittest


def case_0000(self, _case_values):
    config = _case_values[0]
    result = simulate(config)
    self.assertEqual(len(result['timeline']), config['ticks'])
    self.assertEqual(result['total'], result['completed'] + result['dropped'] + result['pending'])
    self.assertEqual(result['total'], sum((r['arrivals'] for r in result['timeline'])))
    self.assertEqual(result['completed'], sum((r['completed'] for r in result['timeline'])))
    self.assertEqual(result['dropped'], sum((r['dropped'] for r in result['timeline'])))
    self.assertEqual(result['cache_hits'], sum((r['cache_hits'] for r in result['timeline'])))
    self.assertTrue(all((r['queued'] <= config['queue_limit'] for r in result['timeline'])))
    self.assertTrue(all((r['completed'] <= r['workers'] * config['capacity'] for r in result['timeline'])))
    self.assertTrue(all((0 <= r['database'] <= 100 for r in result['timeline'])))
    self.assertTrue(all((config['workers'] <= r['workers'] <= config['max_workers'] for r in result['timeline'])))
    self.assertTrue(0 <= result['p95'] <= config['ticks'])


def case_0001(self, _case_values):
    r = simulate({'traffic': 0})
    self.assertEqual((r['total'], r['p95'], r['cpu']), (0, 0, 0))


def case_0002(self, _case_values):
    r = simulate({'traffic': 1})
    self.assertEqual(r['completed'], r['total'])


def case_0003(self, _case_values):
    r = simulate({'cache': 100, 'db_capacity': 1})
    self.assertEqual(r['completed'], r['total'])
    self.assertEqual(r['database'], 0)


def case_0004(self, _case_values):
    r = simulate({'autoscale': True, 'traffic': 80, 'cache': 100})
    self.assertGreater(r['timeline'][-1]['workers'], 3)


def case_0005(self, _case_values):
    for data in ({'ticks': 0}, {'traffic': True}, {'cache': 101}, {'workers': 9}, {'pattern': 'bad'}, {'unknown': 1}):
        with self.subTest(data=data), self.assertRaises(ValueError):
            simulate(data)


def case_0006(self, _case_values):
    r = compare({'traffic': 40})
    self.assertEqual(len(r), 5)
    self.assertGreater(r['Caching']['completed'], r['Baseline']['completed'])


def case_0007(self, _case_values):
    self.assertEqual(simulate({'pattern': 'random'}), simulate({'pattern': 'random'}))


def case_0008(self, _case_values):
    r = simulate(_case_values[0])
    expected = [min(t + 2, _case_values[1]) for t in range(25)]
    self.assertEqual([x['workers'] for x in r['timeline']], expected)
    self.assertEqual(r['worker_ticks'], sum(expected))
    self.assertEqual(r['timeline'][-1]['workers'], _case_values[2])
    self.assertEqual(r['completed'], 10 * sum(expected))


def case_0009(self, _case_values):
    r = simulate(_case_values[0])
    self.assertEqual(r['completed'], _case_values[1])
    self.assertEqual(r['cache_hits'], r['completed'])
    self.assertEqual(r['database'], 0.0)
    self.assertEqual(r['p95'], 1)
    self.assertEqual(r['pending'], 0)


def case_0010(self, _case_values):
    r = simulate(_case_values[0])
    self.assertEqual(r['completed'], _case_values[1])
    self.assertEqual(r['pending'], _case_values[2])
    self.assertEqual(r['database'], 100.0)
    self.assertEqual(r['cache_hits'], 0)
    self.assertEqual(r['dropped'], 0)
    self.assertTrue(any(('Database saturation' in x for x in r['recommendations'])))


def case_0011(self, _case_values):
    config = _case_values[0]
    r = compare(config)
    self.assertEqual(set(r), {'Caching', 'Database tuning', 'More workers', 'Baseline', 'Autoscaling'})
    self.assertEqual(r['Baseline'], simulate(config))
    self.assertEqual(r['Caching']['config']['cache'], 60)
    self.assertEqual(r['More workers']['config']['workers'], 4)
    self.assertEqual(r['Database tuning']['config']['db_capacity'], 10)
    self.assertTrue(r['Autoscaling']['config']['autoscale'])
    self.assertGreaterEqual(r['Database tuning']['completed'], r['Baseline']['completed'])


def case_0012(self, _case_values):
    values = _case_values[0]
    self.assertEqual(percentile(values, _case_values[1]), _case_values[2])
    self.assertEqual(values, _case_values[3])


def case_0013(self, _case_values):
    r = simulate(_case_values[0])
    self.assertEqual(r['completed'], 5)
    self.assertEqual(r['pending'], _case_values[1])
    self.assertEqual(r['dropped'], _case_values[2])
    self.assertEqual(r['timeline'][0]['queued'], _case_values[3])
    self.assertTrue(any(('Backlog detected' in x for x in r['recommendations'])))


def case_0014(self, _case_values):
    r = simulate(_case_values[0])
    arrivals = [x['arrivals'] for x in r['timeline']]
    self.assertEqual(r['completed'], r['total'])
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(r['pending'], 0)
    self.assertEqual(arrivals, [_case_values[1] * (3 if t % 10 in (4, 5, 6) else 1) for t in range(20)])


def case_0015(self, _case_values):
    r = simulate(_case_values[0])
    arrivals = [x['arrivals'] for x in r['timeline']]
    self.assertEqual(r['completed'], r['total'])
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(r['pending'], 0)
    self.assertEqual(arrivals, [_case_values[1] * (t + 1) // 20 for t in range(20)])


def case_0016(self, _case_values):
    r = simulate(_case_values[0])
    arrivals = [x['arrivals'] for x in r['timeline']]
    self.assertEqual(r['completed'], r['total'])
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(r['pending'], 0)
    self.assertTrue(all((0 <= x <= _case_values[1] for x in arrivals)))
    self.assertEqual(r, simulate(_case_values[2]))


def case_0017(self, _case_values):
    r = simulate(_case_values[0])
    arrivals = [x['arrivals'] for x in r['timeline']]
    self.assertEqual(r['completed'], r['total'])
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(r['pending'], 0)
    self.assertEqual(arrivals, _case_values[1] * 20)


def case_0018(self, _case_values):
    with self.assertRaises(ValueError):
        Config.parse(_case_values[0])


def case_0019(self, _case_values):
    r = simulate(_case_values[0])
    self.assertEqual(r['throughput'], _case_values[1])
    self.assertEqual(r['completed'], _case_values[2])
    self.assertEqual(r['cpu'], 100.0)
    self.assertEqual(r['pending'], 0)
    self.assertEqual(r['dropped'], 0)
    self.assertEqual(r['mean_latency'], 1.0)


class ConsolidatedRegression(unittest.TestCase):
    """Original test cases, one independently reported result per scenario."""
    pass

register_cases(ConsolidatedRegression, globals(), Path(__file__).with_name("consolidated_cases.json"))
