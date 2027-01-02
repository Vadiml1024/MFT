"""Proposed O1 software tests; authored but NOT RUN in the design contribution.
No likelihood evaluations or optimizer calls. Future execution must be recorded.
"""
import unittest
from iv_b_optimizer_gate_o1 import (
    Decision, Disposition as D, EXPECTED_STARTS, OptimizationBudgetExhausted,
    ResourceAbort, ProvenanceError, campaign_decision, classify_exception,
    exact_box_residual, exact_coverage, screen_endpoint, successor_allowed,
    variance_band,
)


class O1PolicyTests(unittest.TestCase):
    def endpoint(self, **changes):
        arguments = dict(point=(0.0,), gradient=(1.0,), bounds=((0.0, 4.0),),
                         optimizer_success=True, observed_checks=("one", "two"),
                         expected_checks=("one", "two"), numerical_checks_passed=True,
                         confirmed_descent=False, curvature_resolved=True)
        arguments.update(changes)
        return screen_endpoint(**arguments)

    def test_exact_lower_and_upper_signs(self):
        self.assertEqual(exact_box_residual((0.0, 4.0), (1.0, -1.0),
                                          ((0.0, 4.0), (0.0, 4.0))), (0.0, 0.0))
        self.assertEqual(exact_box_residual((0.0, 4.0), (-1.0, 1.0),
                                          ((0.0, 4.0), (0.0, 4.0))), (1.0, 1.0))

    def test_near_boundary_is_not_exact_boundary(self):
        v = 1e-15
        self.assertTrue(variance_band(v)[0])
        self.assertEqual(exact_box_residual((v,), (1.0,), ((0.0, 4.0),)), (1.0,))
        self.assertEqual(self.endpoint(point=(v,)).disposition, D.REJECTED_STATIONARITY)

    def test_infeasible_and_nonfinite_rejected(self):
        for value in (-1.0, 5.0, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                exact_box_residual((value,), (0.0,), ((0.0, 4.0),))

    def test_numerical_budget_is_fatal(self):
        result = classify_exception(ArithmeticError("integration evaluation budget exceeded"))
        self.assertEqual(result.disposition, D.NUMERICAL_FATAL)

    def test_explicit_optimizer_budget_is_distinct(self):
        result = classify_exception(OptimizationBudgetExhausted("objective-call ceiling"))
        self.assertEqual(result.disposition, D.OPTIMIZER_BUDGET_EXHAUSTED)

    def test_other_exception_classes(self):
        for error, expected in ((ResourceAbort(), D.RESOURCE_ABORT),
                                (ProvenanceError(), D.PROVENANCE_BLOCKED),
                                (RuntimeError(), D.UNEXPECTED_FATAL)):
            self.assertEqual(classify_exception(error).disposition, expected)

    def test_coverage_is_not_just_a_count(self):
        self.assertFalse(exact_coverage(("a", "a"), ("a", "b")))
        self.assertFalse(exact_coverage(("b", "a"), ("a", "b")))
        self.assertFalse(exact_coverage((), ()))
        self.assertTrue(exact_coverage(("a", "b"), ("a", "b")))

    def test_descent_overrides_success(self):
        self.assertEqual(self.endpoint(confirmed_descent=True).disposition, D.REJECTED_DESCENT)

    def test_numerical_failure_precedes_success(self):
        self.assertEqual(self.endpoint(numerical_checks_passed=False).disposition, D.NUMERICAL_FATAL)

    def test_unresolved_curvature_is_not_pass(self):
        self.assertEqual(self.endpoint(curvature_resolved=False).disposition, D.CURVATURE_INCONCLUSIVE)

    def test_empty_campaign_is_incomplete(self):
        self.assertEqual(campaign_decision(()).disposition, D.INCOMPLETE)

    def test_budget_exhaustion_stops_successor(self):
        row = (EXPECTED_STARTS[0], classify_exception(OptimizationBudgetExhausted()))
        self.assertFalse(successor_allowed((row,)))

    def test_complete_ordered_campaign_is_only_finite_screen(self):
        rows = tuple((name, self.endpoint()) for name in EXPECTED_STARTS)
        decision = campaign_decision(rows)
        self.assertEqual(decision.disposition, D.FINITE_SCREEN_PASSED)
        self.assertFalse(decision.release_for_fitting)
        self.assertFalse(successor_allowed(rows))

    def test_nonboolean_flags_block(self):
        self.assertEqual(self.endpoint(optimizer_success="yes").disposition, D.PROVENANCE_BLOCKED)


if __name__ == "__main__":
    unittest.main()
