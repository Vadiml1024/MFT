"""Bounded public-data acquisition/schema audit; no fitting or row publication.
Run: python acquire_public.py --dataset k2pj67kvzf --version 2
Raw bytes exist only in process memory. Output contains metadata/hashes/schema.
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import platform
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

MAX_BYTES = 10 * 1024 * 1024
USER_AGENT = 'MFT-020-public-provenance-audit/1.0'


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_public(url: str) -> tuple[bytes, str]:
    p = urllib.parse.urlparse(url)
    host = (p.hostname or '').lower()
    allowed = (host == 'mendeley.com' or host.endswith('.mendeley.com')
               or host.endswith('.amazonaws.com'))
    if p.scheme != 'https' or p.username or p.password or not allowed:
        raise ValueError('URL outside public HTTPS provider allowlist')
    req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT,
                                              'Accept': '*/*'})
    with urllib.request.urlopen(req, timeout=30) as response:
        raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('Response exceeds 10 MiB cap')
        return raw, urllib.parse.urlparse(response.url).hostname or ''


def inspect_stata(raw: bytes) -> dict:
    import pandas as pd
    with pd.io.stata.StataReader(io.BytesIO(raw), convert_categoricals=False) as reader:
        labels = reader.variable_labels()
        frame = reader.read()
    return {'pandas': pd.__version__, 'rows': len(frame), 'columns': len(frame.columns),
            'schema': [{'name': str(c), 'label': labels.get(c, ''),
                        'dtype': str(frame[c].dtype),
                        'missing': int(frame[c].isna().sum()),
                        'distinct_nonmissing': int(frame[c].nunique(dropna=True))}
                       for c in frame.columns]}


def audit(dataset: str, version: int) -> dict:
    if not re.fullmatch(r'[a-z0-9]{10}', dataset) or version < 1:
        raise ValueError('Invalid dataset identifier or version')
    report = {'dataset': dataset, 'version_requested': version,
              'doi': f'10.17632/{dataset}.{version}',
              'utc': datetime.now(timezone.utc).isoformat(),
              'python': platform.python_version(),
              'purpose': 'acquisition and schema only; no model fitting',
              'raw_rows_published': 0, 'models_fitted': 0,
              'attempts': [], 'files': []}
    urls = [f'https://data.mendeley.com/public-api/datasets/{dataset}?version={version}',
            f'https://api.data.mendeley.com/datasets/{dataset}?version={version}']
    metadata = None
    for url in urls:
        try:
            raw, host = read_public(url)
            item = json.loads(raw)
            if not isinstance(item, dict):
                raise ValueError('Metadata is not an object')
            actual_version = item.get('version')
            if isinstance(actual_version, dict):
                actual_version = actual_version.get('version')
            if int(actual_version) != version:
                raise ValueError('Metadata version mismatch')
            if str(item.get('id', dataset)) != dataset:
                raise ValueError('Metadata dataset mismatch')
            report['attempts'].append({'url': url, 'status': 'metadata_received',
                                       'bytes': len(raw), 'sha256': digest(raw),
                                       'response_host': host})
            metadata = item
            break
        except Exception as exc:
            report['attempts'].append({'url': url, 'status': 'failed',
                                       'error_type': type(exc).__name__,
                                       'error': str(exc)[:240]})
    if metadata is None:
        report['status'] = 'BLOCKED_METADATA_ACQUISITION'
        return report
    licence = metadata.get('data_licence') or metadata.get('licence') or metadata.get('license')
    report['licence_metadata'] = licence
    licence_text = json.dumps(licence, ensure_ascii=False).lower()
    permitted = ('creativecommons.org/licenses/by/4.0' in licence_text
                 or 'creative commons attribution 4.0' in licence_text
                 or 'cc by 4.0' in licence_text or 'cc-by-4.0' in licence_text)
    if not permitted:
        report['status'] = 'BLOCKED_UNVERIFIED_LICENCE'
        return report
    entries = metadata.get('files', [])
    if not entries:
        listing_url = (f'https://data.mendeley.com/public-api/datasets/{dataset}'
                       f'/files?folder_id=root&version={version}')
        try:
            raw, host = read_public(listing_url)
            entries = json.loads(raw)
            report['file_listing'] = {'url': listing_url, 'bytes': len(raw),
                                      'sha256': digest(raw), 'response_host': host}
        except Exception as exc:
            report['status'] = 'BLOCKED_FILE_LISTING'
            report['file_listing_error'] = type(exc).__name__ + ': ' + str(exc)[:240]
            return report
    if not isinstance(entries, list):
        report['status'] = 'BLOCKED_FILE_SCHEMA'
        return report
    report['advertised_file_count'] = len(entries)
    for entry in entries[:8]:
        name = str(entry.get('filename') or entry.get('name') or '')
        result = {'id': entry.get('id'), 'name': name}
        if not name.lower().endswith(('.dta', '.do')):
            result['status'] = 'not_requested_file_type'
            report['files'].append(result)
            continue
        detail = entry.get('content_details') or {}
        url = detail.get('download_url') or entry.get('download_url')
        if not url:
            result['status'] = 'BLOCKED_NO_PROVIDER_DOWNLOAD_URL'
            report['files'].append(result)
            continue
        try:
            raw, host = read_public(url)
            result.update(status='RAW_BYTES_ACQUIRED', bytes=len(raw),
                          sha256=digest(raw), response_host=host)
            if name.lower().endswith('.dta'):
                try:
                    result['stata'] = inspect_stata(raw)
                except Exception as exc:
                    result['schema_error'] = type(exc).__name__ + ': ' + str(exc)[:240]
            else:
                result['script_line_count'] = len(raw.splitlines())
                # Commands only, not script strings or embedded data.
                commands = {}
                for line in raw.decode('utf-8', errors='replace').splitlines():
                    m = re.match(r'^\s*(regress|reg|qreg|sqreg|mca|recode|drop|keep|merge|reshape|generate|gen|replace|tabulate|tab|ttest)\b', line)
                    if m:
                        commands[m.group(1)] = commands.get(m.group(1), 0) + 1
                result['script_command_counts'] = commands
                result['script_not_executed'] = True
            del raw
        except Exception as exc:
            result.update(status='DOWNLOAD_FAILED', error_type=type(exc).__name__,
                          error=str(exc)[:240])
        report['files'].append(result)
    acquired = [f for f in report['files'] if f.get('status') == 'RAW_BYTES_ACQUIRED']
    report['status'] = 'ACQUIRED_WITHIN_SCOPE' if acquired else 'BLOCKED_RAW_ACQUISITION'
    report['raw_data_acquired'] = any(f['name'].lower().endswith('.dta') for f in acquired)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', default='k2pj67kvzf')
    parser.add_argument('--version', type=int, default=2)
    args = parser.parse_args()
    report = audit(args.dataset, args.version)
    print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    return 0 if report.get('raw_data_acquired') else 2


if __name__ == '__main__':
    sys.exit(main())
