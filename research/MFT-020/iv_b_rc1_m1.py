"""RC1-M1: one new artificial memory-envelope probe; not an RC1 rerun."""
from __future__ import annotations
import argparse, datetime, errno, json, mmap, os, pathlib, platform, resource, sys, time
from iv_b_rc1 import MIB, atomic, encoded, lock, prctl, proc, seal, sha, supervise, verify_sources


def probe(d):
    start = proc(os.getpid())
    limits = list(resource.getrlimit(resource.RLIMIT_AS))
    if start['address_bytes'] >= 1024*MIB or limits != [1024*MIB,1024*MIB]:
        atomic(d/'memory-probe.json',dict(status='INVALID_START',identity=start,limits=limits));return 2
    rejected=False; detail=None
    try:
        mapping=mmap.mmap(-1,1024*MIB)
    except (MemoryError,OSError) as exc:
        if isinstance(exc,OSError) and exc.errno!=errno.ENOMEM:raise
        rejected=True; detail=dict(type=type(exc).__name__,errno=getattr(exc,'errno',None))
    else:
        mapping.close()
    atomic(d/'memory-probe.json',dict(status='PASS' if rejected else 'FAILED',identity=start,
        final_identity=proc(os.getpid()),limits=limits,requested_mapping_bytes=1024*MIB,
        pages_touched=0,allocation_rejected=rejected,exception=detail))
    return 0 if rejected else 2


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['manifest','rc1','output']:p.add_argument('--'+key,type=pathlib.Path,required=True)
    for key in ['manifest-sha256','source-commit']:p.add_argument('--'+key,required=True)
    a=p.parse_args();m=verify_sources(a.manifest,a.manifest_sha256)
    raw=a.rc1.read_bytes();e=json.loads(raw);old=e['payload']
    if sha(raw)!=m['rc1_final_sha256'] or e!=seal(old) or old['status']!='PASS' or len(old['cases'])!=8 or not all(c['passed'] for c in old['cases']):
        raise ValueError('RC1 prerequisite mismatch')
    if platform.system()!='Linux' or platform.python_version()!='3.13.5':raise ValueError('environment mismatch')
    prctl(36,1);a.output.mkdir();lock(a.output/'M1-attempt.lock')
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    # The hard ceilings must permit the declared worker soft-limit increases after fork.
    resource.setrlimit(resource.RLIMIT_CPU,(5,12))
    resource.setrlimit(resource.RLIMIT_AS,(256*MIB,1024*MIB))
    begin=time.monotonic();initial=proc(os.getpid())
    out=dict(protocol='RC1-M1-r1',attempt=1,source_commit=a.source_commit,
        manifest_sha256=a.manifest_sha256,rc1_final_sha256=sha(raw),status='RUNNING',
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        guardian_initial=initial,guardian_limits=dict(cpu=list(resource.getrlimit(resource.RLIMIT_CPU)),address=list(resource.getrlimit(resource.RLIMIT_AS))),
        limits=dict(worker_cpu=2,worker_wall=5,worker_address=1024*MIB,guardian_soft_address=256*MIB,
            campaign_cpu=10,campaign_wall=15,nominal_concurrent_address=1280*MIB),
        numerical_model_evaluations=0,optimizer_starts=0,empirical_fits=0,bootstrap_replicates=0,run_id=None,job_id=None)
    atomic(a.output/'start.json',seal(out))
    try:
        if initial['address_bytes']>=256*MIB:raise ValueError('guardian exceeds intended soft envelope before probe')
        r=supervise(probe,a.output/'probe',cpu=2,wall=5,memory=1024*MIB)
        q=json.loads((a.output/'probe/memory-probe.json').read_text())
        final=proc(os.getpid());u=resource.getrusage(resource.RUSAGE_SELF)
        out.update(measurement=r,probe=q,guardian_final=final,
            guardian_cpu_seconds=u.ru_utime+u.ru_stime,total_cpu_seconds=u.ru_utime+u.ru_stime+r['child_cpu_seconds'])
        good=(r['exit_code']==0 and r['reason'] is None and not r['remaining_group'] and q['status']=='PASS'
            and q['final_identity']['address_bytes']<1024*MIB and final['address_bytes']<256*MIB
            and r['peak_group_address_bytes']<=1024*MIB and r['child_cpu_seconds']<=2.25
            and out['total_cpu_seconds']<=10)
        out['status']='PASS' if good else 'FAILED'
    except BaseException as exc:
        out['status']='FAILED';out['exception']=dict(type=type(exc).__name__,message=str(exc))
    out['wall_seconds']=time.monotonic()-begin
    if out['wall_seconds']>15:out['status']='FAILED'
    out['ended_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    out['scope']='One finite virtual-address rejection probe; no RSS, cgroup, adversarial or power-loss guarantee'
    atomic(a.output/'final.json',seal(out));print('RC1-M1',out['status'],flush=True)
    return 0 if out['status']=='PASS' else 1

if __name__=='__main__':sys.exit(main())
