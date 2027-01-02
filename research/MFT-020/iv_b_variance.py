"""Exploratory variance-coordinate candidate; not an activated empirical method.
PR50 vector Simpson rule retained; final score uses the Gaussian heat identity.
Parameter order: beta, log(s), amplitude, log(radius), variance v=tau**2.
"""
from __future__ import annotations
import math
from dataclasses import dataclass
import numpy as np
from scipy.optimize import brentq
from scipy.special import expit, log_expit

CATEGORIES = np.array([0, *range(10, 180, 20), 190])
LOG_NORMAL = .5 * math.log(2 * math.pi)
RIDGE = .01

@dataclass
class Integral:
    logp: float
    gradient: np.ndarray  # individual locations, log(s), variance
    evaluations: int
    relative_error: float
    tail_mass: float
    tail_gradient: float


def observations(c, mu, s, z, tau):
    """Vectorized stable log probabilities and analytical conditional scores."""
    z = np.atleast_1d(z)
    m = np.asarray(mu)[None, :] + tau*z[:, None]
    y = np.searchsorted(CATEGORIES, c)
    a = ((y-1)*.2-m)/s
    b = (y*.2-m)/s
    sa, sb = expit(a), expit(-b)
    gap = .2/s
    lp = log_expit(b)+log_expit(-a)+np.log(-np.expm1(-gap))
    dm = (sa-sb)/s
    ds = a*sa-b*sb-gap/np.expm1(gap)
    lo, hi = y == 0, y == 10
    lp[:, lo] = log_expit(b[:, lo])
    dm[:, lo] = -sb[:, lo]/s
    ds[:, lo] = -b[:, lo]*sb[:, lo]
    lp[:, hi] = log_expit(-a[:, hi])
    dm[:, hi] = sa[:, hi]/s
    ds[:, hi] = a[:, hi]*sa[:, hi]
    return lp, dm, ds


def heat_score(c, mu, s, z, tau, dm):
    """Half of g''/g for a shared location shift; finite even at variance zero."""
    m = np.asarray(mu)[None, :] + tau*np.atleast_1d(z)[:, None]
    y = np.searchsorted(CATEGORIES, c)
    a, b = ((y-1)*.2-m)/s, (y*.2-m)/s
    ha, hb = expit(a)*expit(-a), expit(b)*expit(-b)
    h = -(ha+hb)/s**2
    h[:, y == 0] = -hb[:, y == 0]/s**2
    h[:, y == 10] = -ha[:, y == 10]/s**2
    return .5*(dm.sum(axis=1)**2+h.sum(axis=1))


def joint(c, mu, s, v, tol=1e-10, max_evaluations=200000):
    """Integrate mass, location/log-scale scores and the variance heat score.

    This is not g_tau/(2 sqrt(v)); no division by a small variance occurs.
    Numerical estimates and tangent tails are not certified error enclosures.
    """
    if not np.isfinite(v) or not 0 <= v <= 4:
        raise ValueError('variance outside [0,4]')
    tau = math.sqrt(v)
    c, mu = np.asarray(c), np.asarray(mu, dtype=float)
    if (c.ndim != 1 or mu.shape != c.shape or not 1 <= len(c) <= 7
        or not np.isin(c, CATEGORIES).all() or not np.isfinite(mu).all()
        or np.max(np.abs(mu)) > 30 or not .019 <= s <= 4.01
        or not np.isfinite(tau) or abs(tau) > 2.01
        or not 1e-13 <= tol <= 1e-7):
        raise ValueError('outside declared synthetic numerical domain')
    if tau == 0:
        lp, dm, ds = observations(c, mu, s, [0.], 0.)
        return Integral(float(lp.sum()), np.r_[dm[0], ds.sum(), heat_score(c, mu, s, [0.], 0., dm)[0]], 0, 0., 0., 0.)
    n = len(c)
    def slope(z):
        return float(tau*observations(c, mu, s, [z], tau)[1].sum()-z)
    bound = n*abs(tau)/s+1
    mode = brentq(slope, -bound, bound, xtol=2e-13, rtol=1e-14, maxiter=120)
    def logf(z):
        return observations(c, mu, s, z, tau)[0].sum(axis=1)-np.asarray(z)**2/2-LOG_NORMAL
    peak = float(logf([mode])[0])
    # Uniform panels and extra near-mode points prevent an undetected narrow peak.
    width = 1/math.sqrt(1+n*(tau/s)**2/2)
    edges = np.unique(np.r_[mode+np.arange(-12., 13.),
                            mode+width*np.array([-4,-2,-1,-.5,.5,1,2,4])])
    edges = edges[(edges >= mode-12) & (edges <= mode+12)]
    evaluations = 0
    def values(z):
        nonlocal evaluations
        evaluations += len(z)
        if evaluations > max_evaluations:
            raise ArithmeticError('integration evaluation budget exceeded')
        lp, dm, ds = observations(c, mu, s, z, tau)
        w = np.exp(lp.sum(axis=1)-z*z/2-LOG_NORMAL-peak)
        score = np.column_stack((np.ones(len(z)), dm, ds.sum(axis=1), heat_score(c, mu, s, z, tau, dm)))
        return w[:, None]*score
    def panels(left, right, depth):
        z = left[:, None]+(right-left)[:, None]*np.array([0,.25,.5,.75,1.])
        v = values(z.ravel()).reshape(len(left), 5, n+3)
        wide = (right-left)[:,None]*(v[:,0]+4*v[:,2]+v[:,4])/6
        fine = (right-left)[:,None]*(v[:,0]+4*v[:,1]+2*v[:,2]+4*v[:,3]+v[:,4])/12
        delta = (fine-wide)/15
        return left, right, depth, fine+delta, np.abs(delta)
    left, right, depth, val, err = panels(edges[:-1], edges[1:], np.zeros(len(edges)-1, int))
    for _ in range(25):
        total, error = val.sum(axis=0), err.sum(axis=0)
        mass = total[0]
        if not (mass > 0 and np.isfinite(total).all() and np.isfinite(error).all()):
            raise ArithmeticError('nonfinite or nonpositive integral')
        scales = mass+np.abs(total)
        scales[0] = mass
        if np.max(error/scales) <= tol:
            break
        bad = np.max(err/scales, axis=1) > tol/len(left)
        if not bad.any():
            bad[np.argmax(np.max(err/scales, axis=1))] = True
        if np.max(depth[bad]) >= 24:
            raise ArithmeticError('integration depth budget exceeded')
        middle = (left[bad]+right[bad])/2
        add = panels(np.r_[left[bad], middle], np.r_[middle, right[bad]],
                     np.r_[depth[bad]+1, depth[bad]+1])
        left, right, depth, val, err = [np.concatenate((old[~bad], new))
                                        for old,new in zip((left,right,depth,val,err),add)]
    else:
        raise ArithmeticError('integration iteration budget exceeded')
    # Concavity tangent bounds for mass AND first absolute normal-coordinate moment.
    ends = np.array([mode-12, mode+12])
    rates = np.array([slope(ends[0]), -slope(ends[1])])
    if (rates <= 0).any():
        raise ArithmeticError('tail derivative sign')
    tail = np.exp(logf(ends)-peak)/rates
    m0 = tail.sum()/mass
    m1 = (tail*(np.abs(ends)+1/rates)).sum()/mass
    b0 = np.sum(2*(np.abs(mu)+1.8)/s+1)
    b1 = 2*n*abs(tau)/s
    numerator_bound = np.r_[np.full(n,m0/s), b0*m0+b1*m1, (n*n+n/2)*m0/(2*s*s)]
    gradient = total[1:]/mass
    tail_gradient = float(np.max((numerator_bound+np.abs(gradient)*m0)/(1+np.abs(gradient))))
    if m0 >= 1e-12 or tail_gradient >= 1e-10:
        raise ArithmeticError('tail bound gate')
    return Integral(float(peak+np.log(mass)), gradient, evaluations,
                    float(np.max(error/scales)), float(m0), tail_gradient)


def mean_jacobian(t, X, d, kind):
    X, d, t = np.asarray(X, float), np.asarray(d, float), np.asarray(t, float)
    p = X.shape[1]
    if kind not in ('H','L') or t.shape != (p+4,) or d.shape != (len(X),):
        raise ValueError('mean design/parameter dimensions')
    if not (np.isfinite(X).all() and np.isfinite(d).all() and (d > 0).all() and np.isfinite(t).all()):
        raise ValueError('nonfinite mean inputs')
    exponent = 1 if kind == 'H' else 2
    kernel = expit(-exponent*(np.log(d)-t[p+2]))
    J = np.zeros((len(X), len(t)))
    J[:,:p] = X
    J[:,p+1] = kernel
    J[:,p+2] = t[p+1]*exponent*kernel*(1-kernel)
    return X@t[:p]+t[p+1]*kernel, J


def objective(t, X, d, c, ids, kind, weighting='participant', tol=1e-10):
    mu, J = mean_jacobian(t,X,d,kind)
    p = X.shape[1]
    ids, c = np.asarray(ids), np.asarray(c)
    if len(c) != len(mu) or ids.shape != c.shape or not len(c):
        raise ValueError('objective dimensions')
    unique = np.unique(ids)
    loss, grad = 0., np.zeros_like(t)
    for ident in unique:
        ix = np.flatnonzero(ids == ident)
        q = joint(c[ix],mu[ix],np.exp(t[p]),t[-1],tol)
        g = J[ix].T@q.gradient[:len(ix)]
        g[p] += q.gradient[-2]
        g[-1] += q.gradient[-1]
        if weighting == 'participant':
            weight = 1/(len(unique)*len(ix))
        elif weighting == 'task':
            weight = 1/len(c)
        elif weighting == 'likelihood':
            weight = 1.
        else:
            raise ValueError('unknown weighting')
        loss -= weight*q.logp
        grad -= weight*g
    loss += RIDGE/2*np.sum(t[1:p]**2)
    grad[1:p] += RIDGE*t[1:p]
    return float(loss), grad



BOUNDARY_TAU = 1e-7

def bounds(p):
    return [(-5.,5.)]+[(-4.,4.)]*(p-1)+[(np.log(.02),np.log(4.)),(0.,6.),(np.log(.001),np.log(10.)),(0.,4.)]


def boundary_band(v):
    """One physical tau band, with inclusive v-space endpoints."""
    return v <= BOUNDARY_TAU**2, v >= (2-BOUNDARY_TAU)**2


def projected_gradient(t, g, box):
    pg = np.array(g, copy=True)
    for j, (lo, hi) in enumerate(box):
        low, high = boundary_band(t[j]) if j == len(t)-1 else (t[j] <= lo+1e-7, t[j] >= hi-1e-7)
        if (low and pg[j] > 0) or (high and pg[j] < 0):
            pg[j] = 0.
    return float(np.max(np.abs(pg)))
