"""Deterministic artificial software fixtures; zero empirical observations."""
import math
import unittest
from observation_model import attenuation, category_probabilities, crossover_bounds, interval_log_probability, participant_folds


class Contracts(unittest.TestCase):
    def test_interior_and_top_bounds(self):
        self.assertEqual(crossover_bounds(160), (160, 180))
        self.assertEqual(crossover_bounds(180), (180, math.inf))

    def test_zero_ambiguity(self):
        self.assertEqual(crossover_bounds(0), (-math.inf, 20))
        self.assertEqual(crossover_bounds(0, all_a=True), (-math.inf, 0))
        self.assertEqual(crossover_bounds(0, all_a=False), (0, 20))

    def test_invalid_is_not_zero(self):
        for value in (None, float('nan'), -20, 200, 21, True, '0'):
            with self.assertRaises(ValueError):
                crossover_bounds(value)
        with self.assertRaises(ValueError):
            crossover_bounds(20, all_a=True)
        with self.assertRaises(ValueError):
            crossover_bounds(0, all_a='false')

    def test_normalization_and_nonnegative(self):
        for mu in (-1000, -20, 0, 90, 180, 1000):
            for scale in (.01, 1, 20, 1000):
                for split in (False, True):
                    p = category_probabilities(mu, scale, split_zero=split)
                    self.assertAlmostEqual(sum(p.values()), 1, places=12)
                    self.assertTrue(all(0 <= v <= 1 for v in p.values()))
                    self.assertEqual(len(p), 11 if split else 10)

    def test_merge_zero_identity(self):
        for mu in (-20, 0, 40, 180):
            p = category_probabilities(mu, 30, split_zero=True)
            q = category_probabilities(mu, 30)
            self.assertAlmostEqual(q['0'], p['all_A'] + p['0'], places=14)
            for value in range(20, 181, 20):
                self.assertEqual(q[str(value)], p[str(value)])

    def test_log_likelihood_tail_stability(self):
        for mu in (-10000, 10000):
            value = interval_log_probability(20, 40, mu, .1)
            self.assertTrue(math.isfinite(value))
            self.assertLess(value, -1000)
        self.assertEqual(interval_log_probability(-math.inf, math.inf, 0, 1), 0)

    def test_ordinary_cdf_agreement(self):
        cdf = lambda x: 1 / (1 + math.exp(-x))
        for lower, upper in ((-2, -1), (-1, 1), (1, 2)):
            self.assertAlmostEqual(math.exp(interval_log_probability(lower, upper, 0, 1)), cdf(upper)-cdf(lower), places=14)

    def test_invalid_likelihood(self):
        for scale in (0, -1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                interval_log_probability(0, 20, 0, scale)
        with self.assertRaises(ValueError):
            interval_log_probability(20, 0, 0, 1)

    def test_half_weight_and_nested_families(self):
        for family in ('hyperbolic', 'lorentzian', 'exponential', 'gaussian', 'generalized'):
            self.assertAlmostEqual(attenuation(.7, .7, family), .5)
            self.assertEqual(attenuation(0, .7, family), 1)
        for d in (.1, 1, 5):
            self.assertEqual(attenuation(d, 1, 'generalized', 1), attenuation(d, 1, 'hyperbolic'))
            self.assertEqual(attenuation(d, 1, 'generalized', 2), attenuation(d, 1, 'lorentzian'))
            self.assertAlmostEqual(attenuation(d, .7, 'lorentzian'), attenuation(d*d, .7*.7, 'hyperbolic'), places=14)

    def test_participant_grouping(self):
        ids = ['fixture_'+str(i) for i in range(11)] * 7
        a = participant_folds(ids)
        b = participant_folds(list(reversed(ids)))
        self.assertEqual(a, list(reversed(b)))
        self.assertTrue(all(a[i] == a[i+11] for i in range(len(a)-11)))
        per_person = a[:11]
        counts = [per_person.count(j) for j in range(5)]
        self.assertLessEqual(max(counts)-min(counts), 1)

    def test_grouping_rejects_missing_or_too_few(self):
        for ids in (['a', None, 'c'], ['a', 'a', 'a'], ['', 'b', 'c']):
            with self.assertRaises(ValueError):
                participant_folds(ids, k=3)


if __name__ == '__main__':
    unittest.main(verbosity=2)
