"""Q1 general heat/moment reference; no model fitting or empirical I/O.
R2 algebra and fixed GL8 rule, extended to v=0 with heat-only evaluation.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize_scalar

class NumericalError(RuntimeError):
    """Fatal numerical failure, never an ordinary failed optimizer start."""

CATS = np.array([0, *range(10, 180, 20), 190])
STEPS = [.03125, .015625, .0078125, .00390625]
NODES = np.array([-.9602898564975363, -.7966664774136267, -.5255324099163290,
    -.1834346424956498, .1834346424956498, .5255324099163290, .7966664774136267, .9602898564975363])
WEIGHTS = np.array([.1012285362903763, .2223810344533745, .3137066458778873,
    .3626837833783620, .3626837833783620, .3137066458778873, .2223810344533745, .1012285362903763])
LOGN = .5*math.log(2*math.pi)

class Reference:
    def __init__(self, c, mu, s, v):
        self.c, self.mu = np.asarray(c), np.asarray(mu, float)
        self.n, self.s, self.v = len(c), float(s), float(v)
        if (self.mu.shape != self.c.shape or not 1 <= self.n <= 7 or
            not np.isin(self.c, CATS).all() or not np.isfinite(self.mu).all() or
            not .019 <= s <= 4.01 or not 0 <= v <= 4):
            raise NumericalError('reference input domain')
        self.y, self.tau = np.searchsorted(CATS, self.c), math.sqrt(v)
        bound = self.n*self.tau/s+1
        opt = minimize_scalar(lambda z:-self.parts([z])[0][0], bounds=(-bound, bound),
            method='bounded', options={'xatol':1e-12, 'maxiter':300})
        if not opt.success or not np.isfinite(opt.fun):
            raise NumericalError('reference mode search')
        self.mode, self.mode_evaluations = float(opt.x), int(opt.nfev)
        self.peak = float(self.parts([self.mode])[0][0])

    def parts(self, z):
        z = np.atleast_1d(z)
        m = self.mu[None, :]+self.tau*z[:, None]
        a, b = ((self.y-1)*.2-m)/self.s, (self.y*.2-m)/self.s
        gap = .2/self.s
        lp = a+np.log(np.expm1(gap))-np.logaddexp(0,a)-np.logaddexp(0,b)
        dm = (expit(a)+expit(b)-1)/self.s
        ds = a*expit(a)-b*expit(-b)-gap/np.expm1(gap)
        ea, eb = np.exp(-np.abs(a)), np.exp(-np.abs(b))
        ha, hb = ea/(1+ea)**2, eb/(1+eb)**2
        h = -(ha+hb)/self.s**2
        lo, hi = self.y == 0, self.y == 10
        lp[:,lo] = -np.logaddexp(0,-b[:,lo])
        dm[:,lo] = -expit(-b[:,lo])/self.s
        ds[:,lo] = -b[:,lo]*expit(-b[:,lo])
        h[:,lo] = -hb[:,lo]/self.s**2
        lp[:,hi] = -np.logaddexp(0,a[:,hi])
        dm[:,hi] = expit(a[:,hi])/self.s
        ds[:,hi] = a[:,hi]*expit(a[:,hi])
        h[:,hi] = -ha[:,hi]/self.s**2
        d2, hh = .5*dm.sum(axis=1)**2, .5*h.sum(axis=1)
        return lp.sum(axis=1)-z*z/2-LOGN, np.column_stack((dm,ds.sum(axis=1),d2+hh)), d2, hh

    def evaluate(self, step):
        panels = int(np.ceil(24/step)); half = 12/panels
        z = ((self.mode-12+(np.arange(panels)+.5)*24/panels)[:,None]+half*NODES).ravel()
        lf, sc, d2, hh = self.parts(z)
        w = np.tile(WEIGHTS*half,panels)*np.exp(lf-self.peak)
        mass = float(w.sum())
        if not mass > 0 or not np.isfinite(mass) or not np.isfinite(sc).all():
            raise NumericalError('reference mass or score')
        heat = (w@sc)/mass
        first, second = float(w@z/mass), float(w@(z*z)/mass)
        moment = None
        if self.v >= .01:
            moment = heat.copy(); moment[-1] = (second-1)/(2*self.v)
        ends = np.array([self.mode-12,self.mode+12])
        el, es, _, _ = self.parts(ends)
        slopes = self.tau*es[:,:self.n].sum(axis=1)-ends
        rates = np.array([slopes[0],-slopes[1]])
        if not np.isfinite(rates).all() or (rates <= 0).any():
            raise NumericalError('reference tail slopes')
        tail0 = np.exp(el-self.peak)/rates
        m0 = float(tail0.sum()/mass)
        m1 = float((tail0*(np.abs(ends)+1/rates)).sum()/mass)
        m2 = float((tail0*(ends**2+2*np.abs(ends)/rates+2/rates**2)).sum()/mass)
        b0 = np.sum(2*(np.abs(self.mu)+1.8)/self.s+1)
        b1 = 2*self.n*self.tau/self.s
        num = np.r_[np.full(self.n,m0/self.s), b0*m0+b1*m1,
            (self.n*self.n+self.n/2)*m0/(2*self.s**2)]
        ht = (num+np.abs(heat)*m0)/(1+np.abs(heat)); mt = None
        if moment is not None:
            mt = ht.copy(); mt[-1] = (m2+abs(second)*m0)/(2*self.v*(1+abs(moment[-1])))
        return dict(panel_width=step,logp=float(self.peak+np.log(mass)),scaled_mass=mass,
            heat=heat.tolist(),moment=None if moment is None else moment.tolist(),
            first_moment=first,second_moment=second,D2_half=float(w@d2/mass),H_half=float(w@hh/mass),
            tail_mass=m0,tail_first=m1,tail_second=m2,heat_tail=ht.tolist(),
            moment_tail=None if mt is None else mt.tolist(),nodes=len(z),endpoints=ends.tolist(),rates=rates.tolist())
