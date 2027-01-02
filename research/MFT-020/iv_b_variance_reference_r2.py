"""Six-case reference-only diagnostic. No optimizer, dataset reader or network I/O.
Run only under protocol-iv-b-variance-reference-r2.md; one attempt, no retries.
"""
from __future__ import annotations
import argparse
import datetime as dt
import hashlib
import importlib
import json
import math
import os
from pathlib import Path
import platform
import resource
import signal
import sys
import tarfile
import time

MAIN = '9a9ff4be3ada3f66dee8fca41508738184969ffb'
SNAPSHOT = '958f73afe1999b164f57b69b7145c7f67b988445'
PROTOCOL_COMMIT = '4101c92acbaa5935a3573b657c2c3a749b7809c6'
CANDIDATE_SHA256 = '83e275a2622befb5a2f20d64f8e2d87aebdd0b8681b9497679d8d344c54bfeba'
PRIOR_SHA256 = 'b2185455a8bac42ea6ddff9077db7a5fda89c36ce9e1b0a93bb52805dbe9a77b'
STEPS = [.03125, .015625, .0078125, .00390625]
CASES = [dict(n=n, v=v, s=.02, c=[0]*n, mu=[13.]*n) for n in [1, 7] for v in [.01, 1., 4.]]

class ProvenanceError(RuntimeError):
    pass

class NumericalError(RuntimeError):
    pass

class DiagnosticTimeout(RuntimeError):
    pass

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def git_blob(data: bytes) -> str:
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

def reference_parts(c, mu, s, tau):
    """R1 reference algebra, independent of the candidate probability routine."""
    y = np.searchsorted(np.array([0, *range(10, 180, 20), 190]), c)
    def parts(z):
        z = np.atleast_1d(z)
        m = mu[None, :] + tau*z[:, None]
        a, b = ((y-1)*.2-m)/s, (y*.2-m)/s
        gap = .2/s
        lp = a+np.log(np.expm1(gap))-np.logaddexp(0, a)-np.logaddexp(0, b)
        dm = (expit(a)+expit(b)-1)/s
        ds = a*expit(a)-b*expit(-b)-gap/np.expm1(gap)
        ea, eb = np.exp(-np.abs(a)), np.exp(-np.abs(b))
        ha, hb = ea/(1+ea)**2, eb/(1+eb)**2
        h = -(ha+hb)/s**2
        lo, hi = y == 0, y == 10
        lp[:, lo] = -np.logaddexp(0, -b[:, lo])
        dm[:, lo] = -expit(-b[:, lo])/s
        ds[:, lo] = -b[:, lo]*expit(-b[:, lo])
        h[:, lo] = -hb[:, lo]/s**2
        lp[:, hi] = -np.logaddexp(0, a[:, hi])
        dm[:, hi] = expit(a[:, hi])/s
        ds[:, hi] = a[:, hi]*expit(a[:, hi])
        h[:, hi] = -ha[:, hi]/s**2
        d2, hh = .5*dm.sum(axis=1)**2, .5*h.sum(axis=1)
        sc = np.column_stack((dm, ds.sum(axis=1), d2+hh))
        return lp.sum(axis=1)-z*z/2-.5*math.log(2*math.pi), sc, d2, hh
    return parts

def reference(case: dict, step: float, mode: float, peak: float, parts) -> dict:
    n, v, s = case['n'], case['v'], case['s']
    nodes = np.array([-.9602898564975363, -.7966664774136267, -.5255324099163290, -.1834346424956498,
                       .1834346424956498, .5255324099163290, .7966664774136267, .9602898564975363])
    weights = np.array([.1012285362903763, .2223810344533745, .3137066458778873, .3626837833783620,
                        .3626837833783620, .3137066458778873, .2223810344533745, .1012285362903763])
    panels = int(np.ceil(24/step))
    half = 12/panels
    z = ((mode-12+(np.arange(panels)+.5)*24/panels)[:, None]+half*nodes).ravel()
    lf, sc, d2, hh = parts(z)
    w = np.tile(weights*half, panels)*np.exp(lf-peak)
    mass = w.sum()
    if not np.isfinite(mass) or mass <= 0 or not np.isfinite(sc).all():
        raise NumericalError('invalid reference mass/scores')
    heat = (w@sc)/mass
    first, second = float(w@z/mass), float(w@(z*z)/mass)
    moment = heat.copy()
    moment[-1] = (second-1)/(2*v)
    ends = np.array([mode-12, mode+12])
    el, es, _, _ = parts(ends)
    slope = math.sqrt(v)*es[:, :n].sum(axis=1)-ends
    rates = np.array([slope[0], -slope[1]])
    if not np.isfinite(rates).all() or (rates <= 0).any():
        raise NumericalError('reference tail derivative sign')
    tail0 = np.exp(el-peak)/rates
    m0 = float(tail0.sum()/mass)
    m1 = float((tail0*(np.abs(ends)+1/rates)).sum()/mass)
    m2 = float((tail0*(ends**2+2*np.abs(ends)/rates+2/rates**2)).sum()/mass)
    b0 = np.sum(2*(np.abs(case['mu'])+1.8)/s+1)
    b1 = 2*n*math.sqrt(v)/s
    numerator = np.r_[np.full(n, m0/s), b0*m0+b1*m1, (n*n+n/2)*m0/(2*s*s)]
    heat_tail = (numerator+np.abs(heat)*m0)/(1+np.abs(heat))
    moment_tail = heat_tail.copy()
    moment_tail[-1] = (m2+abs(second)*m0)/(2*v*(1+abs(moment[-1])))
    pos, neg = float(w@np.maximum(sc[:, -1], 0)/mass), float(w@np.minimum(sc[:, -1], 0)/mass)
    d2mean, hmean = float(w@d2/mass), float(w@hh/mass)
    return dict(panel_width=step, panels=panels, quadrature_nodes=len(z), endpoint_evaluations=2,
        logp=float(peak+np.log(mass)), scaled_mass=float(mass), heat_gradient=heat.tolist(),
        moment_gradient=moment.tolist(), posterior_first_moment=first, posterior_second_moment=second,
        heat_positive=pos, heat_negative=neg, posterior_D2_half=d2mean, posterior_H_half=hmean,
        heat_signed_cancellation_ratio=(pos-neg)/abs(float(heat[-1])) if heat[-1] != 0 else None,
        heat_D2_H_cancellation_ratio=(d2mean-hmean)/abs(float(heat[-1])) if heat[-1] != 0 else None,
        endpoints=ends.tolist(), outward_rates=rates.tolist(), tail_mass=m0, tail_abs_first=m1,
        tail_second=m2, first_moment_tail_error=m1+abs(first)*m0, second_moment_tail_error=m2+abs(second)*m0,
        heat_gradient_tail=heat_tail.tolist(), moment_gradient_tail=moment_tail.tolist())

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source-commit', required=True)
    ap.add_argument('--prior-archive', type=Path, required=True)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
    resource.setrlimit(resource.RLIMIT_CPU, (40, 40))
    begin = time.perf_counter()
    out = dict(status='RUNNING', attempt=1, base_main=MAIN, research_snapshot=SNAPSHOT,
        protocol_commit=PROTOCOL_COMMIT, source_commit=args.source_commit, run_id=None, job_id=None,
        empirical_fits=0, optimizer_starts=0, bootstrap_replicates=0, seed=None, synthetic_only=True,
        started_utc=dt.datetime.now(dt.timezone.utc).isoformat(), command=sys.argv,
        threads={k:os.environ.get(k) for k in ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS']},
        limits=dict(internal_wall_seconds=40, external_wall_seconds=43, cpu_seconds=40, address_bytes=1024**3),
        source_sha256={Path(__file__).name:sha(Path(__file__).read_bytes())}, rows=[], checks=[], failures=[])
    def save():
        out['elapsed_seconds'] = time.perf_counter()-begin
        out['peak_rss_kib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        out['user_cpu_seconds'] = resource.getrusage(resource.RUSAGE_SELF).ru_utime
        out['system_cpu_seconds'] = resource.getrusage(resource.RUSAGE_SELF).ru_stime
        args.output.parent.mkdir(exist_ok=True, parents=True)
        temp = args.output.with_suffix('.tmp')
        temp.write_text(json.dumps(out, indent=2, allow_nan=False)+'\n')
        temp.replace(args.output)
    def gate(name, value, limit, where, strict=False):
        ok = bool(math.isfinite(value) and (value < limit if strict else value <= limit))
        row = dict(name=name, value=float(value) if math.isfinite(value) else str(value),
                   limit=limit, strict=strict, context=where, passed=ok)
        out['checks'].append(row)
        if not ok:
            out['failures'].append(row)
            save()
            raise NumericalError('final/tail gate: '+name)
    def alarm(*_):
        raise DiagnosticTimeout('40-second internal wall budget')
    signal.signal(signal.SIGALRM, alarm)
    signal.alarm(40)
    save()
    try:
        if any(x != '1' for x in out['threads'].values()):
            raise ProvenanceError('single-thread environment required')
        raw = args.prior_archive.read_bytes()
        if sha(raw) != PRIOR_SHA256:
            raise ProvenanceError('r1 archive checksum mismatch')
        with tarfile.open(args.prior_archive) as tar:
            manifest = json.load(tar.extractfile('manifest.json'))
            for name, info in manifest['files'].items():
                b = tar.extractfile(name).read()
                if len(b) != info['bytes'] or sha(b) != info['sha256']:
                    raise ProvenanceError('prior payload mismatch: '+name)
            prior = json.load(tar.extractfile('numerics.json'))
        if prior['status'] != 'FAILED' or len(prior['failures']) != 1:
            raise ProvenanceError('unexpected prior failure inventory')
        out['prior_archive_sha256'] = PRIOR_SHA256
        out['prior_manifest_verified'] = True
        out['prior_failure'] = prior['failures']
        out['prior_failed_case'] = prior['rows'][-1]
        candidate_file = Path(__file__).with_name('iv_b_variance.py')
        cb = candidate_file.read_bytes()
        if sha(cb) != CANDIDATE_SHA256:
            raise ProvenanceError('candidate changed from r1')
        out['source_sha256'][candidate_file.name] = sha(cb)
        out['candidate_git_blob'] = git_blob(cb)
        out['input_sha256'] = sha(json.dumps(CASES, sort_keys=True, separators=(',', ':')).encode())
        global np, scipy, expit, minimize_scalar
        import numpy as np
        import scipy
        from scipy.special import expit
        from scipy.optimize import minimize_scalar
        candidate = importlib.import_module('iv_b_variance')
        out['versions'] = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)
        save()
        for index, case in enumerate(CASES):
            row = dict(index=index, **case, status='RUNNING', resolutions=[])
            out['rows'].append(row)
            q = candidate.joint(case['c'], case['mu'], case['s'], case['v'])
            row['candidate'] = dict(logp=q.logp, gradient=q.gradient.tolist(), evaluations=q.evaluations,
                relative_error=q.relative_error, tail_mass=q.tail_mass, tail_gradient=q.tail_gradient)
            gate('candidate_mass_tail', q.tail_mass, 1e-12, index, True)
            gate('candidate_gradient_tail', q.tail_gradient, 1e-10, index, True)
            parts = reference_parts(np.array(case['c']), np.array(case['mu']), case['s'], math.sqrt(case['v']))
            bound = case['n']*math.sqrt(case['v'])/case['s']+1
            opt = minimize_scalar(lambda z:-parts([z])[0][0], bounds=(-bound, bound), method='bounded',
                                  options={'xatol':1e-12, 'maxiter':300})
            if not opt.success:
                raise NumericalError('reference mode search failed')
            mode = float(opt.x)
            peak = float(parts([mode])[0][0])
            row['mode'] = dict(value=mode, peak=peak, evaluations=int(opt.nfev), peak_evaluations=1)
            for step in STEPS:
                r = reference(case, step, mode, peak, parts)
                row['resolutions'].append(r)
                gate('reference_mass_tail', r['tail_mass'], 1e-12, [index, step], True)
                for name in ['heat_gradient_tail', 'moment_gradient_tail']:
                    gate(name, max(r[name]), 1e-10, [index, step], True)
                save()
            finest, previous = row['resolutions'][-1], row['resolutions'][-2]
            scale = 1+np.abs(finest['heat_gradient'])
            row['adjacent_mesh_diagnostics'] = []
            for j in range(3):
                a, b = row['resolutions'][j:j+2]
                dd = dict(coarse=a['panel_width'], fine=b['panel_width'], log_difference=a['logp']-b['logp'])
                for name in ['heat_gradient', 'moment_gradient']:
                    delta = np.asarray(a[name])-b[name]
                    dd[name+'_signed_difference'] = delta.tolist()
                    dd[name+'_scaled_difference'] = (np.abs(delta)/scale).tolist()
                dd['coarse_pair_exceeds_original_tolerances'] = bool(abs(dd['log_difference']) > 1e-7 or
                    max(dd['heat_gradient_scaled_difference']+dd['moment_gradient_scaled_difference']) > 2e-6)
                row['adjacent_mesh_diagnostics'].append(dd)
            gate('finest_pair_log', abs(previous['logp']-finest['logp']), 1e-7, index)
            gate('candidate_log', abs(q.logp-finest['logp']), 1e-7, index)
            for name in ['heat_gradient', 'moment_gradient']:
                gate('finest_pair_'+name, float(np.max(np.abs(np.asarray(previous[name])-finest[name])/scale)), 2e-6, index)
                gate('candidate_'+name, float(np.max(np.abs(q.gradient-finest[name])/scale)), 2e-6, index)
            gate('finest_identity_agreement', float(np.max(np.abs(np.asarray(finest['heat_gradient'])-finest['moment_gradient'])/scale)), 2e-6, index)
            row['status'] = 'PASS_WITHIN_REFERENCE_SCOPE'
            print('CASE', index, 'n', case['n'], 'v', case['v'], 'heat', finest['heat_gradient'][-1],
                  'moment', finest['moment_gradient'][-1], 'coarse_flags',
                  [x['coarse_pair_exceeds_original_tolerances'] for x in row['adjacent_mesh_diagnostics']], flush=True)
            save()
        out['status'] = 'COMPLETED'
        out['conclusion'] = 'PASS_WITHIN_SIX_CASE_REFERENCE_SCOPE_ONLY'
        out['production_candidate_released'] = False
    except BaseException as exc:
        out['status'] = 'TIMED_OUT' if isinstance(exc, DiagnosticTimeout) else 'FAILED'
        out['exception'] = dict(type=type(exc).__name__, message=str(exc))
        print(out['status'], repr(exc), flush=True)
    finally:
        signal.alarm(0)
        out['ended_utc'] = dt.datetime.now(dt.timezone.utc).isoformat()
        save()
    print('STATUS', out['status'], 'checks', len(out['checks']), 'failures', len(out['failures']), flush=True)
    return 0 if out['status'] == 'COMPLETED' and not out['failures'] else 1

if __name__ == '__main__':
    sys.exit(main())
