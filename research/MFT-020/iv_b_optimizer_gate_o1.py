"""O1 proposed decision helpers. No likelihood, optimizer, subprocess or I/O.

STATICALLY REVIEWED ONLY. This is not an executable fitting driver, evidence
binder, authorization mechanism, or proof of a minimum. Its future caller must
verify immutable manifests, raw operands and supervisor receipts separately.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import math
from typing import Sequence

KKT_TOL = 1e-4
BOUNDARY_TAU = 1e-7
EXPECTED_STARTS = ("H-fold-1", "H-fold-2", "L-fold-1")


class Disposition(str, Enum):
    FINITE_SCREEN_PASSED = "FINITE_SCREEN_PASSED"
    REJECTED_STATIONARITY = "REJECTED_STATIONARITY"
    REJECTED_DESCENT = "REJECTED_DESCENT"
    CURVATURE_INCONCLUSIVE = "CURVATURE_INCONCLUSIVE"
    OPTIMIZER_NOT_CONVERGED = "OPTIMIZER_NOT_CONVERGED"
    OPTIMIZER_BUDGET_EXHAUSTED = "OPTIMIZER_BUDGET_EXHAUSTED"
    NUMERICAL_FATAL = "NUMERICAL_FATAL"
    PROVENANCE_BLOCKED = "PROVENANCE_BLOCKED"
    RESOURCE_ABORT = "RESOURCE_ABORT"
    UNEXPECTED_FATAL = "UNEXPECTED_FATAL"
    INCOMPLETE = "INCOMPLETE"


class OptimizationBudgetExhausted(RuntimeError):
    """Only the independently counted optimizer-call/iteration cap uses this."""


class ProvenanceError(RuntimeError):
    pass


class ResourceAbort(RuntimeError):
    pass


@dataclass(frozen=True)
class Decision:
    disposition: Disposition
    reason: str
    # Always false: this module cannot authorize a further experiment or fitting.
    release_for_fitting: bool = field(default=False, init=False)


def _number(value: float) -> float:
    # Serialized input is expected to contain ordinary finite JSON numbers.
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("a finite real number is required")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("a finite real number is required")
    return result


def exact_box_residual(
    point: Sequence[float], gradient: Sequence[float],
    bounds: Sequence[tuple[float, float]],
) -> tuple[float, ...]:
    """Unscaled coordinatewise first-order residual for minimization on a box.

    At an EXACT lower bound require g>=0; at an EXACT upper bound require g<=0.
    An interior point, even inside a reporting band, requires g=0. No snapping,
    tolerance-band clipping, parameter transformation, or objective call occurs.
    This is not asserted equal to SciPy's internal projected-gradient metric.
    """
    if not point or len(point) != len(gradient) or len(point) != len(bounds):
        raise ValueError("nonempty matching dimensions required")
    residual = []
    for x0, g0, pair in zip(point, gradient, bounds):
        if len(pair) != 2:
            raise ValueError("each bound must be a pair")
        x, g, lo, hi = map(_number, (x0, g0, pair[0], pair[1]))
        if not lo < hi or not lo <= x <= hi:
            raise ValueError("invalid box or infeasible point")
        residual.append(max(0.0, -g) if x == lo else
                        max(0.0, g) if x == hi else abs(g))
    return tuple(residual)


def variance_band(variance: float) -> tuple[bool, bool]:
    """Preserve the Q2 physical tau band as a REPORT, never as exact activity."""
    value = _number(variance)
    if not 0.0 <= value <= 4.0:
        raise ValueError("variance outside [0,4]")
    return value <= BOUNDARY_TAU**2, value >= (2.0 - BOUNDARY_TAU)**2


def classify_exception(error: BaseException) -> Decision:
    """No message matching and no reclassification of quadrature budget errors."""
    if isinstance(error, OptimizationBudgetExhausted):
        kind = Disposition.OPTIMIZER_BUDGET_EXHAUSTED
    elif isinstance(error, ProvenanceError):
        kind = Disposition.PROVENANCE_BLOCKED
    elif isinstance(error, ResourceAbort):
        kind = Disposition.RESOURCE_ABORT
    elif isinstance(error, (ArithmeticError, ValueError)):
        kind = Disposition.NUMERICAL_FATAL
    else:
        kind = Disposition.UNEXPECTED_FATAL
    return Decision(kind, type(error).__name__)


def exact_coverage(observed: Sequence[str], expected: Sequence[str]) -> bool:
    """Compare a nonempty ordered, duplicate-free list of assertion identifiers."""
    return bool(expected) and all(isinstance(s, str) and bool(s) for s in expected) \
        and len(set(expected)) == len(expected) \
        and all(isinstance(s, str) and bool(s) for s in observed) \
        and tuple(observed) == tuple(expected)


def screen_endpoint(
    *, point: Sequence[float], gradient: Sequence[float],
    bounds: Sequence[tuple[float, float]], optimizer_success: bool,
    observed_checks: Sequence[str], expected_checks: Sequence[str],
    numerical_checks_passed: bool, confirmed_descent: bool,
    curvature_resolved: bool,
) -> Decision:
    """Policy kernel for evidence ALREADY verified by a future trusted binder.

    Boolean arguments are not evidence themselves. This helper checks decision
    precedence, not their truth, hashes, thresholds, Hessians, or completeness of
    the expected-check manifest. It cannot be used alone as a release gate.
    """
    flags = (optimizer_success, numerical_checks_passed, confirmed_descent,
             curvature_resolved)
    if any(type(flag) is not bool for flag in flags):
        return Decision(Disposition.PROVENANCE_BLOCKED, "non-boolean status")
    if not exact_coverage(observed_checks, expected_checks):
        return Decision(Disposition.PROVENANCE_BLOCKED, "assertion coverage")
    if not numerical_checks_passed:
        return Decision(Disposition.NUMERICAL_FATAL, "numerical checks failed")
    try:
        residual = exact_box_residual(point, gradient, bounds)
    except (TypeError, ValueError, OverflowError) as error:
        return Decision(Disposition.NUMERICAL_FATAL, type(error).__name__)
    # Evidence of descent outranks a solver's success flag or small gradient.
    if confirmed_descent:
        return Decision(Disposition.REJECTED_DESCENT, "verified feasible decrease")
    if not optimizer_success:
        return Decision(Disposition.OPTIMIZER_NOT_CONVERGED, "solver did not succeed")
    if max(residual) >= KKT_TOL:
        return Decision(Disposition.REJECTED_STATIONARITY, "exact-box residual")
    if not curvature_resolved:
        return Decision(Disposition.CURVATURE_INCONCLUSIVE, "unresolved curvature")
    return Decision(Disposition.FINITE_SCREEN_PASSED,
                    "finite declared screens only; not a minimum certificate")


def campaign_decision(rows: Sequence[tuple[str, Decision]]) -> Decision:
    """An empty result or missing start can never become campaign success."""
    observed = tuple(name for name, _ in rows)
    if not exact_coverage(observed, EXPECTED_STARTS):
        return Decision(Disposition.INCOMPLETE, "required start identities missing or reordered")
    for _, decision in rows:
        if decision.disposition != Disposition.FINITE_SCREEN_PASSED:
            return Decision(decision.disposition, "at least one declared start did not pass")
    return Decision(Disposition.FINITE_SCREEN_PASSED,
                    "three specified starts screened; no global or empirical release")


def successor_allowed(rows: Sequence[tuple[str, Decision]]) -> bool:
    """Protocol policy only: caller must also enforce authorization and resources.

    Stop the proposed campaign on ANY nonpassing start, including ordinary
    optimizer exhaustion. Do not retry, substitute a start or continue silently.
    """
    if len(rows) >= len(EXPECTED_STARTS):
        return False
    names = tuple(name for name, _ in rows)
    if names != EXPECTED_STARTS[:len(rows)]:
        return False
    return all(d.disposition == Disposition.FINITE_SCREEN_PASSED for _, d in rows)
