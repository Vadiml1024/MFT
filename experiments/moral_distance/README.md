# MFT-002 computational record

Deterministic mathematical comparisons only. No human observations, data fitting or random seeds.

- `node compare.mjs` (modern Node.js; no third-party packages) regenerates comparison.csv and comparison.svg. The computational function was executed in the JavaScript V8 tool runtime (8 check groups passed); the Node filesystem wrapper was not executed in this session. Exact V8 version not exposed.
- `python -m pip install scipy==1.17.0` in a suitable isolated Python environment, then `python verify.py`. Actually executed with Python 3.13.5 and SciPy 1.17.0; see [captured output](verification_output.txt). This uses independently implemented formulas, finite differences, numerical integration and root finding, rather than the primary JS functions.
- [CSV](comparison.csv) and [plot](comparison.svg) use common half-weight radius. Tiny positive numbers may print as zero in the six-decimal verification output; they are not mathematically zero.
- [Working paper](../../research/working_papers/MFT-002.md). Role passes were within one assistant session, not independently staffed labs.
