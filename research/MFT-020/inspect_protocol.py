"""Static source/codebook checks for the already acquired Booysen V2 files.
No regression, prediction, participant records, or outcome-effect estimates.
"""
from __future__ import annotations
import io
import json
from datetime import datetime, timezone
import pandas as pd
from acquire_public import read_public, digest

EXPECTED = {
    '.dta': '005626ec7f866d60af1719753d1c9f8ef9f68f97d01ea3a79080bb9601668a45',
    '.do': '8509bcc1e451ae378252be132057e6c6d4c20c7671dd2b674762d26122c5ba9f',
}


def main() -> None:
    base = 'https://data.mendeley.com/public-api/datasets/k2pj67kvzf'
    metadata = json.loads(read_public(base + '?version=2')[0])
    assert metadata['version'] == 2
    assert 'creativecommons.org/licenses/by/4.0' in metadata['data_licence']['url']
    entries = json.loads(read_public(base + '/files?folder_id=root&version=2')[0])
    report = {'utc': datetime.now(timezone.utc).isoformat(), 'dataset': '10.17632/k2pj67kvzf.2',
              'purpose': 'static schema, coding and public source script inspection',
              'models_fitted': 0, 'participant_rows_published': 0, 'sha256': {}}
    source = None
    for entry in entries:
        name = entry['filename']
        suffix = next((ext for ext in EXPECTED if name.lower().endswith(ext)), None)
        if suffix is None:
            continue
        raw = read_public(entry['content_details']['download_url'])[0]
        if digest(raw) != EXPECTED[suffix]:
            raise ValueError('Provider bytes differ from frozen acquisition hash')
        report['sha256'][suffix] = digest(raw)
        if suffix == '.do':
            source = raw.decode('utf-8-sig', errors='strict')
            continue
        with pd.io.stata.StataReader(io.BytesIO(raw), convert_categoricals=False) as reader:
            report['value_labels'] = {str(name): {str(k): str(v) for k, v in labels.items()} for name, labels in reader.value_labels().items()}
            frame = reader.read()
        report['rows'] = len(frame)
        report['participants_sid'] = int(frame['sid'].nunique())
        counts = frame.groupby('sid').size()
        report['records_per_participant'] = {'min': int(counts.min()), 'max': int(counts.max())}
        report['pid_unique'] = bool(frame['pid'].is_unique)
        report['id_sid_bijection'] = bool(frame[['id','sid']].drop_duplicates().shape[0] == frame['sid'].nunique() == frame['id'].nunique())
        report['sub_sample_1_nonmissing'] = int(frame['sub_sample_1'].notna().sum())
        report['sub_sample_1_values'] = sorted(float(x) for x in frame['sub_sample_1'].dropna().unique())
        kept = frame['sub_sample_1'].eq(1)
        report['sub_sample_1_participants'] = int(frame.loc[kept, 'sid'].nunique())
        report['task_switch_counts'] = {str(k): int(v) for k,v in frame['task_switch'].value_counts(dropna=False).items()}
        report['task_zero_counts'] = {str(k): int(v) for k,v in frame['task_zero'].value_counts(dropna=False).items()}
        report['subsample_matches_no_multiple_switch'] = bool(kept.equals(frame['task_switch'].eq(0)))
        report['task_zero_all_have_crossover_2_zero'] = bool(frame.loc[frame['task_zero'].eq(1), 'crossover_2'].eq(0).all())
        report['task_zero_retained_in_primary_subsample'] = int((kept & frame['task_zero'].eq(1)).sum())
        report['crossover_2_zero_not_task_zero'] = int((frame['crossover_2'].eq(0) & frame['task_zero'].eq(0) & kept).sum())
        report['observed_crossover_grids'] = {c: sorted(float(x) for x in frame[c].dropna().unique()) for c in ('crossover_1','crossover_2')}
        report['rank_grid'] = sorted(float(x) for x in frame['social_distance'].dropna().unique())
        report['independent_measurement_fields'] = [c for c in ('sd_psych','sd_know','sd_comm','sd_distance') if c in frame]
        del frame
    print('BEGIN_STATIC_AUDIT_JSON')
    print(json.dumps(report, indent=2, allow_nan=False))
    print('END_STATIC_AUDIT_JSON')
    # The deposited .do is public analysis source, not a participant-data file.
    # Abort publication if it appears to contain an inline Stata data block.
    if source is not None:
        import re
        if re.search(r'^\s*(input|infile|infix|datalines)\b', source, re.I | re.M):
            print('PUBLIC_SCRIPT_NOT_PRINTED: possible inline data; inspect privately')
        else:
            print('BEGIN_PUBLIC_SOURCE_DO_NOT_EXECUTED')
            print(source)
            print('END_PUBLIC_SOURCE_DO_NOT_EXECUTED')


if __name__ == '__main__':
    main()
