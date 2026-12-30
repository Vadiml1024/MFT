"""Draft crossover likelihood and grouping contracts; no estimator or empirical fit.
Money is in original Rand units. The latent-threshold observation model is an
assumption, not a reconstruction of omitted binary choices or a moral score.
"""
from __future__ import annotations
import hashlib
import math
from collections.abc import Sequence


def _logsigmoid(x: float) -> float:
    return -math.log1p(math.exp(-x)) if x >= 0 else x - math.log1p(math.exp(x))


def crossover_bounds(value: float, *, all_a: bool | None = None) -> tuple[float, float]:
    """None: zero conflates all-A and a switch at zero; False: known switch.
    True: documented all-A, only compatible with recorded crossover zero.
    No inference from absent all-A flags; missingness is not a zero response.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError('Crossover must be a documented finite monetary value')
    if not math.isfinite(value) or value not in range(0, 181, 20):
        raise ValueError('Crossover outside the documented 0,20,...,180 grid')
    if all_a is not None and type(all_a) is not bool:
        raise ValueError('all_a must be a documented Boolean or None')
    if all_a:
        if value != 0:
            raise ValueError('all-A contradicts nonzero recorded crossover')
        return (-math.inf, 0.0)
    if value == 0:
        return (-math.inf if all_a is None else 0.0, 20.0)
    return (float(value), math.inf if value == 180 else float(value + 20))


def interval_log_probability(lower: float, upper: float, mu: float, scale: float) -> float:
    """Log P(lower <= T < upper), T logistic(mu,scale), stably in the tails."""
    if not math.isfinite(mu) or not math.isfinite(scale) or scale <= 0:
        raise ValueError('Finite location and finite positive scale required')
    if math.isnan(lower) or math.isnan(upper) or lower >= upper:
        raise ValueError('Ordered nonempty interval required')
    if lower == -math.inf and upper == math.inf:
        return 0.0
    if lower == -math.inf:
        return _logsigmoid((upper - mu) / scale)
    if upper == math.inf:
        return _logsigmoid((mu - lower) / scale)
    a, b = (lower - mu) / scale, (upper - mu) / scale
    delta = (lower - upper) / scale
    if delta >= 0:
        raise ArithmeticError('Interval is unresolved at floating-point precision')
    # F(b)-F(a) = sigmoid(b)*sigmoid(-a)*(1-exp(a-b)).
    return _logsigmoid(b) + _logsigmoid(-a) + math.log(-math.expm1(delta))


def category_probabilities(mu: float, scale: float, *, split_zero: bool = False) -> dict[str, float]:
    result = {}
    if split_zero:
        result['all_A'] = math.exp(interval_log_probability(-math.inf, 0, mu, scale))
    for value in range(0, 181, 20):
        bounds = crossover_bounds(value, all_a=False if split_zero else None)
        result[str(value)] = math.exp(interval_log_probability(*bounds, mu, scale))
    return result


def attenuation(distance: float, radius: float, family: str, exponent: float = 2.0) -> float:
    """Matched half-weight-radius conventions; these do not validate the scale."""
    if not math.isfinite(distance) or distance < 0 or not math.isfinite(radius) or radius <= 0:
        raise ValueError('Nonnegative finite distance and positive finite radius required')
    if family not in ('flat', 'hyperbolic', 'lorentzian', 'exponential', 'gaussian', 'generalized'):
        raise ValueError('Unknown attenuation family')
    if not math.isfinite(exponent) or exponent <= 0:
        raise ValueError('Positive finite exponent required')
    if family == 'flat' or distance == 0:
        return 1.0
    log_ratio = math.log(distance) - math.log(radius)
    if family in ('exponential', 'gaussian'):
        log_power = log_ratio * (1 if family == 'exponential' else 2)
        if log_power > 700:
            return 0.0
        return math.exp(-math.log(2) * math.exp(log_power))
    n = {'hyperbolic': 1.0, 'lorentzian': 2.0, 'generalized': exponent}[family]
    return math.exp(_logsigmoid(-n * log_ratio))


def participant_folds(ids: Sequence[str | int], *, k: int = 5, seed: int = 2020) -> list[int]:
    """Deterministic grouping utility, not anonymization. No stratifying by outcome."""
    if isinstance(k, bool) or not isinstance(k, int) or k < 2:
        raise ValueError('At least two folds required')
    if any(isinstance(i, bool) or not isinstance(i, (str, int)) or i == '' for i in ids):
        raise ValueError('Nonmissing documented participant identifiers required')
    keys = [(type(i).__name__, str(i)) for i in ids]
    unique = set(keys)
    if len(unique) < k:
        raise ValueError('Fewer distinct participants than folds')
    ordered = sorted(unique, key=lambda x: (hashlib.sha256(f'{seed}:{x[0]}:{x[1]}'.encode()).digest(), x))
    assignment = {key: n % k for n, key in enumerate(ordered)}
    return [assignment[key] for key in keys]
