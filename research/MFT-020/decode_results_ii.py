"""Restore the exact executed aggregate JSON; no network or participant data.
Run: python research/MFT-020/decode_results_ii.py
The four base64 parts are a lossless transport of one XZ stream, not four studies.
"""
from __future__ import annotations
import argparse
import base64
import hashlib
import json
import lzma
from pathlib import Path

EXPECTED = '0aeacb4c55fe9d5374e3cb6ac587aecd7e5c32cd6082bd5303d2ddef435a4a63'
PART_BLOBS = ['5793b7320e5871a6d073b59fcb630b060bfd3444', '74cc46f09eed0d3c9bdc72bbecd57870f79ede7e', 'a51cda9ad0c20f573d726dca095ad90ae49af24d', 'eb67ae4df6c48bdb2ee34905dcfffbfdf1b53673']

def restore() -> bytes:
    folder = Path(__file__).with_name('results')
    parts = []
    for i, expected in enumerate(PART_BLOBS):
        raw = (folder / f'empirical-ii-results.xz.b64.part{i}').read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        if blob != expected:
            raise ValueError(f'Archive part {i} failed integrity check')
        parts.append(b''.join(raw.split()))
    compressed = base64.b64decode(b''.join(parts), validate=True)
    if len(compressed) != 24912:
        raise ValueError('Unexpected compressed size')
    raw = lzma.decompress(compressed, memlimit=256 * 1024 * 1024)
    if len(raw) != 127605 or hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise ValueError('Executed JSON hash mismatch')
    return raw

def percentile(values: list[float], q: float) -> float:
    ordered = sorted(values)
    x = (len(ordered) - 1) * q
    lo = int(x)
    hi = min(lo + 1, len(ordered) - 1)
    return ordered[lo] + (x - lo) * (ordered[hi] - ordered[lo])

def check_report(data: dict) -> dict:
    v = data['empirical_validation']
    b = v['primary_full_refit_bootstrap']
    assert data['snapshot'] == 'd3e8bb9263805ff4f4e0a34857cefac04969ab0c'
    assert data['participant_rows_published'] == 0
    assert len(v['models']) == 13
    assert sum(len(m['fits']) for m in v['models'].values()) == 65
    assert sum(f['tasks'] for f in v['folds']) == 642
    assert sum(f['participants'] for f in v['folds']) == 107
    assert b['successful'] == 199 and len(b['differences']) == 199 and not b['failures']
    interval = [percentile(b['differences'], q) for q in [.025, .975]]
    assert max(abs(a - c) for a, c in zip(interval, b['percentile_95'])) < 1e-14
    difference = v['models']['R.L']['person_balanced_logloss'] - v['models']['R.H']['person_balanced_logloss']
    assert abs(difference - b['point_difference']) < 1e-14
    comparisons = [r['published_check'] for r in data['translated_source_regressions'] if 'published_check' in r]
    errors = [abs(e) for r in comparisons for e in r['differences']]
    assert len(comparisons) == 13 and len(errors) == 52
    return {'archive_sha256': EXPECTED, 'archive_check': 'PASS', 'primary_difference': difference,
            'bootstrap_interval_recomputed': interval, 'published_comparisons_meeting_frozen_tolerance': sum(e <= .00051 for e in errors),
            'published_comparisons_within_0_001': sum(e <= .001 for e in errors),
            'maximum_published_discrepancy': max(errors), 'participant_rows_published': 0}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results') / 'empirical-ii-results.json')
    args = parser.parse_args()
    raw = restore()
    report = check_report(json.loads(raw))
    if args.output.exists() and args.output.read_bytes() != raw:
        raise FileExistsError('Refusing to overwrite a different output file')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(raw)
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
