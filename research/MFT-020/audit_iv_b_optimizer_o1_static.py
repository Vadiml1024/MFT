"""Read-only source/syntax and exact-rational illustrations; no model execution.
Does NOT import the proposed gate or execute its fourteen tests.
"""
from __future__ import annotations
import ast
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = '1662564342c06c2e78d3b0afa1a3b19e908e9ab9'


def main():
    checks = []
    def record(name, condition, evidence):
        checks.append(dict(name=name, passed=bool(condition), evidence=evidence))
        if not condition:
            raise AssertionError(name)
    files = {}
    for name in ('iv_b_optimizer_gate_o1.py', 'test_iv_b_optimizer_gate_o1.py'):
        raw = (ROOT / name).read_bytes()
        tree = ast.parse(raw, filename=name)
        compile(tree, name, 'exec')  # compile only: no import/eval/exec of that code
        files[name] = dict(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                          git_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest())
        record('syntax:'+name, True, 'ast.parse plus compile; code object not executed')
        if name.startswith('test_'):
            names = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)
                     and n.name.startswith('test_')]
            record('authored_tests', len(names)==14 and len(set(names))==14, names)
        else:
            imports = sorted({n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)} |
                             {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names})
            record('gate_import_scope', set(imports) <= {'__future__','dataclasses','enum','math','typing'}, imports)
            forbidden = {'minimize','joint','objective','Popen','system','eval','exec'}
            calls = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
            record('no_named_model_or_launcher_call', not (calls & forbidden), sorted(calls & forbidden))
    # Exact illustrations of the derivative identity, not MFT evaluations.
    # For F(v)=sum a_k v^k, L(tau)=sum a_k tau^(2k):
    # L'(0)=0, L''(0)=2*a_1=2*F'(0). Check polynomial basis k=0..4.
    for k in range(5):
        tau_first = Q(1) if 2*k == 1 else Q(0)
        tau_second = Q(2) if 2*k == 2 else Q(0)
        v_first = Q(1) if k == 1 else Q(0)
        record('polynomial_identity_k'+str(k), tau_first == 0 and tau_second == 2*v_first,
               dict(L_tau_zero=str(tau_first), L_tautau_zero=str(tau_second), F_v_zero=str(v_first)))
    v = Q(1,10**15)
    record('band_is_not_exact_face', 0 < v <= Q(1,10**14) and v/2-v < 0,
           dict(v=str(v), derivative='1', feasible_change=str(v/2-v)))
    h2 = ((Q(2),Q(-4)),(Q(-4),Q(2)))
    record('mixed_direction_counterexample', h2[0][0] > 0 and h2[1][1] > 0
           and sum(sum(row) for row in h2) == -4, 'positive axes; (1,1)^T H (1,1)=-4')
    h3 = tuple(tuple(Q(1) if i==j else Q(-3,5) for j in range(3)) for i in range(3))
    minors = [h3[i][i]*h3[j][j]-h3[i][j]*h3[j][i] for i in range(3) for j in range(i+1,3)]
    q3 = sum(sum(row) for row in h3)
    record('pairwise_positive_but_three_way_descent', all(x == Q(16,25) for x in minors) and q3 == Q(-3,5),
           dict(two_by_two_determinants=[str(x) for x in minors], all_ones_quadratic=str(q3)))
    record('semidefinite_is_not_sufficient', -Q(1,10)**4 < 0,
           '-x^4 has first/second derivatives zero at zero but a negative value at x=1/10')
    # These decimal strings are quoted from the pinned working paper, not a
    # freshly reconstructed raw result. We check only their stated KKT sign.
    for label, value in (('H1','-0.2036875290612457'),('H2','-0.22492010179521743')):
        g = Q(value)
        record('published_variance_sign_'+label, g < 0 and -g > Q(1,10000),
               dict(quoted_derivative=value, source='MFT-020-tranche-4b-boundary.md; not a new raw-payload audit'))
    raw = Path(__file__).read_bytes()
    files[Path(__file__).name] = dict(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                                    git_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest())
    out = dict(base=BASE, scope='static source and exact-rational arithmetic only',
               checks=checks, passed=len(checks), failures=0, source_files=files,
               policy_runtime_tests='NOT_RUN', model_evaluations=0, optimizer_starts=0,
               fault_injections=0, empirical_fits=0, bootstrap_replicates=0,
               independent_external_review=False, candidate='NOT_RELEASED_FOR_FITTING')
    path = ROOT/'results'/'iv-b-optimizer-o1-static.json'
    with path.open('x') as stream:
        json.dump(out, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(json.dumps({k:out[k] for k in ('passed','failures','policy_runtime_tests','model_evaluations','optimizer_starts')}))
    print(json.dumps(files, indent=2))


if __name__ == '__main__':
    main()
