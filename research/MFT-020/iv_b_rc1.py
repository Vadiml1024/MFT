"""RC1 r1: one-attempt artificial resource/orchestration qualification, no model imports.
The reusable supervisor is Linux-only and is NOT an adversarial security boundary.
"""
from __future__ import annotations
import argparse, ctypes, datetime, errno, hashlib, json, mmap, os, pathlib, platform
import resource, signal, sys, time, traceback

CASES = ['normal','cpu','wall','memory','parent_interrupt','checkpoint_interrupt','child_failure','duplicate']
MIB = 1024**2

def encoded(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()

def sha(b):
    return hashlib.sha256(b).hexdigest()

def seal(x):
    return {'payload':x,'payload_sha256':sha(encoded(x))}

def atomic(path, value):
    """Atomic namespace replacement plus file and directory fsync, not a power-loss proof."""
    path=pathlib.Path(path); temporary=path.with_name(path.name+'.tmp')
    with temporary.open('wb') as f:
        f.write(encoded(value)+b'\n');f.flush();os.fsync(f.fileno())
    os.replace(temporary,path)
    fd=os.open(path.parent,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)

def lock(path):
    with pathlib.Path(path).open('x') as f:
        f.write('one attempt; never delete to restart\n');f.flush();os.fsync(f.fileno())

def prctl(option, value):
    libc=ctypes.CDLL(None,use_errno=True)
    if libc.prctl(option,value,0,0,0)!=0:
        raise OSError(ctypes.get_errno(),'prctl unavailable')

def proc(pid):
    try:
        x=pathlib.Path(f'/proc/{pid}/stat').read_text().rsplit(')',1)[1].split()
        return dict(pid=int(pid),state=x[0],ppid=int(x[1]),pgrp=int(x[2]),session=int(x[3]),
                    cpu=(int(x[11])+int(x[12]))/os.sysconf('SC_CLK_TCK'),start_ticks=int(x[19]),address_bytes=int(x[20]))
    except (FileNotFoundError,ProcessLookupError):return None

def members(pgid):
    found=[]
    for p in pathlib.Path('/proc').iterdir():
        if p.name.isdigit():
            x=proc(int(p.name))
            if x is not None and x['pgrp']==pgid:found.append(x)
    return found

def verify_sources(manifest, expected_sha):
    raw=manifest.read_bytes()
    if sha(raw)!=expected_sha:raise ValueError('source manifest checksum')
    m=json.loads(raw)
    for name,h in m['files'].items():
        if sha((manifest.parent/name).read_bytes())!=h:raise ValueError('source mismatch: '+name)
    return m

def supervise(function, directory, *, cpu=2, wall=5., memory=128*MIB, injection=None):
    """One direct worker session; adopt/reap orphan descendants. No automatic retry."""
    d=pathlib.Path(directory);d.mkdir();lock(d/'attempt.lock')
    before=time.monotonic();parent=os.getpid()
    atomic(d/'launch-intent.json',dict(status='LAUNCH_INTENT',cpu=cpu,wall=wall,address_bytes=memory,injection=injection))
    pid=os.fork()
    if pid==0:
        try:
            os.setsid();prctl(1,signal.SIGKILL)
            if os.getppid()!=parent:os._exit(98)
            resource.setrlimit(resource.RLIMIT_CORE,(0,0))
            resource.setrlimit(resource.RLIMIT_CPU,(cpu,cpu))
            resource.setrlimit(resource.RLIMIT_AS,(memory,memory))
            resource.setrlimit(resource.RLIMIT_FSIZE,(2*MIB,2*MIB))
            atomic(d/'worker-start.json',dict(pid=os.getpid(),ppid=os.getppid(),pgid=os.getpgrp(),
                identity=proc(os.getpid()),limits=dict(cpu=resource.getrlimit(resource.RLIMIT_CPU),address=resource.getrlimit(resource.RLIMIT_AS)),
                proc_limits=pathlib.Path('/proc/self/limits').read_text()))
            with (d/'stdout.log').open('wb') as out,(d/'stderr.log').open('wb') as err:
                os.dup2(out.fileno(),1);os.dup2(err.fileno(),2)
                code=function(d)
                sys.stdout.flush();sys.stderr.flush()
            os._exit(int(code or 0))
        except BaseException:
            with (d/'exception.log').open('w') as f:traceback.print_exc(file=f)
            os._exit(97)
    atomic(d/'spawned.json',dict(pid=pid,identity=proc(pid),status='RUNNING'))
    reaped=[];signals=[];reason=None;term_at=None;direct=None;identity=proc(pid)
    peak_group_address=0;peak_child_cpu=0.;last_members=[]
    def kill_group(sig,label):
        nonlocal last_members
        last_members=members(pid)
        if last_members:
            try:os.killpg(pid,sig);signals.append(dict(signal=int(sig),reason=label,elapsed=time.monotonic()-before))
            except ProcessLookupError:pass
    while True:
        while True:
            try:r,status,u=os.wait4(-1,os.WNOHANG)
            except ChildProcessError:break
            if not r:break
            item=dict(pid=r,exit_code=os.waitstatus_to_exitcode(status),user_cpu=u.ru_utime,system_cpu=u.ru_stime,peak_rss_kib=u.ru_maxrss)
            reaped.append(item)
            if r==pid:direct=item
        live=members(pid);elapsed=time.monotonic()-before
        peak_group_address=max(peak_group_address,sum(x['address_bytes'] for x in live))
        peak_child_cpu=max([peak_child_cpu]+[x['cpu'] for x in live])
        if direct is not None and not live:break
        if direct is not None:
            kill_group(signal.SIGKILL,'remaining_group_after_leader_exit')
        if reason is None and injection and (d/'fault-ready.json').exists():
            reason=injection
            try:os.kill(pid,signal.SIGKILL);signals.append(dict(signal=9,reason=injection,elapsed=elapsed,target=pid))
            except ProcessLookupError:pass
        if reason is None and peak_child_cpu>cpu+.25:
            reason='CPU_GUARD';kill_group(signal.SIGKILL,reason)
        if reason is None and elapsed>=wall:
            reason='WALL_GUARD';term_at=time.monotonic();kill_group(signal.SIGTERM,reason)
        if term_at is not None and time.monotonic()-term_at>=.2:
            kill_group(signal.SIGKILL,'WALL_ESCALATION');term_at=None
        if elapsed>=wall+1:
            kill_group(signal.SIGKILL,'EMERGENCY_CLEANUP')
        if elapsed>=wall+2:
            raise RuntimeError('cleanup deadline; no successor permitted')
        time.sleep(.01)
    result=dict(pid=pid,initial_identity=identity,reason=reason,signals=signals,reaped=reaped,
        exit_code=direct['exit_code'],wall_seconds=time.monotonic()-before,
        child_cpu_seconds=sum(x['user_cpu']+x['system_cpu'] for x in reaped),
        peak_group_address_bytes=peak_group_address,peak_sampled_child_cpu=peak_child_cpu,
        remaining_group=members(pid),status='EXITED',successor_launched=False)
    atomic(d/'reconciliation.json',seal(result))
    return result

def workload(name,d):
    if name=='normal':
        atomic(d/'checkpoint.json',seal(dict(sequence=1,status='COMPLETE')));return 0
    if name=='cpu':
        until=time.monotonic()+4
        n=0
        while time.monotonic()<until:n=(n+1)%1000003
        atomic(d/'unexpected-cpu-survival.json',dict(iterations=n));return 3
    if name=='wall':
        signal.signal(signal.SIGTERM,signal.SIG_IGN);time.sleep(8);return 3
    if name=='memory':
        try:a=mmap.mmap(-1,160*MIB)
        except (MemoryError,OSError) as e:
            if isinstance(e,OSError) and e.errno!=errno.ENOMEM:raise
            atomic(d/'memory.json',dict(status='ALLOCATION_REJECTED',exception=type(e).__name__,errno=getattr(e,'errno',None)));return 0
        a.close();atomic(d/'memory.json',dict(status='UNEXPECTED_ALLOCATION_SUCCESS'));return 3
    if name=='parent_interrupt':
        parent=os.getpid();child=os.fork()
        if child==0:
            prctl(1,signal.SIGKILL)
            if os.getppid()!=parent:os._exit(98)
            atomic(d/'grandchild.json',dict(identity=proc(os.getpid())))
            time.sleep(8);os._exit(3)
        until=time.monotonic()+2
        while not (d/'grandchild.json').exists() and time.monotonic()<until:time.sleep(.01)
        if not (d/'grandchild.json').exists():return 4
        atomic(d/'fault-ready.json',dict(child=child));time.sleep(8);return 3
    if name=='checkpoint_interrupt':
        atomic(d/'checkpoint.json',seal(dict(sequence=0,status='PREVIOUS_COMMITTED')))
        with (d/'checkpoint.json.tmp').open('wb') as f:
            f.write(b'{"payload":');f.flush();os.fsync(f.fileno())
        atomic(d/'fault-ready.json',dict(status='PARTIAL_TEMP_WRITTEN'));time.sleep(8);return 3
    if name=='child_failure':
        atomic(d/'failure.json',dict(status='FAILED',reason='deliberate stub failure'));return 17
    raise ValueError(name)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--manifest',type=pathlib.Path,required=True);ap.add_argument('--manifest-sha256',required=True);ap.add_argument('--source-commit',required=True);ap.add_argument('--output',type=pathlib.Path,required=True);a=ap.parse_args()
    m=verify_sources(a.manifest,a.manifest_sha256)
    if platform.system()!='Linux' or platform.python_version()!='3.13.5':raise RuntimeError('unapproved RC1 environment')
    prctl(36,1)  # PR_SET_CHILD_SUBREAPER: explicit unsupported-platform failure.
    a.output.mkdir();lock(a.output/'RC1-attempt.lock')
    resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_AS,(128*MIB,128*MIB));resource.setrlimit(resource.RLIMIT_CPU,(5,5))
    start=time.monotonic();cpu0=time.process_time()
    out=dict(protocol='RC1-r1',source_commit=a.source_commit,source_manifest_sha256=a.manifest_sha256,
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='RUNNING',attempt=1,
        versions=dict(python=platform.python_version(),kernel=platform.release(),machine=platform.machine()),
        cases=[],numerical_model_evaluations=0,optimizer_starts=0,empirical_fits=0,bootstrap_replicates=0,run_id=None,job_id=None,
        budgets=dict(worker_cpu=2,guardian_cpu=5,campaign_cpu=30,campaign_wall=90,worker_address=128*MIB,campaign_address_reservation=512*MIB))
    atomic(a.output/'start.json',seal(out))
    try:
        for name in CASES:
            if time.monotonic()-start>80 or time.process_time()-cpu0+sum(x.get('measurement',{}).get('child_cpu_seconds',0) for x in out['cases'])>25:
                raise RuntimeError('campaign reserve exhausted')
            d=a.output/name
            if name=='duplicate':
                d.mkdir();lock(d/'attempt.lock');blocked=False
                try:lock(d/'attempt.lock')
                except FileExistsError:blocked=True
                row=dict(name=name,passed=blocked,workers_launched=0,observed='DUPLICATE_REJECTED' if blocked else 'UNEXPECTED_ACCEPT')
            else:
                r=supervise(lambda p:workload(name,p),d,wall=1. if name=='wall' else 5.,injection=name if name in ['parent_interrupt','checkpoint_interrupt'] else None)
                start_record=json.loads((d/'worker-start.json').read_text())
                good=not r['remaining_group'] and r['wall_seconds']<=6 and bool(r['reaped']) and start_record['limits']==dict(cpu=[2,2],address=[128*MIB,128*MIB])
                if name=='normal':
                    good &= r['exit_code']==0 and json.loads((d/'checkpoint.json').read_text())==seal(dict(sequence=1,status='COMPLETE'))
                elif name=='cpu':
                    good &= r['exit_code']==-signal.SIGKILL and r['reason'] is None and 1.5<=r['child_cpu_seconds']<=2.25 and not (d/'unexpected-cpu-survival.json').exists()
                elif name=='wall':
                    good &= r['exit_code']==-signal.SIGKILL and r['reason']=='WALL_GUARD' and r['wall_seconds']<=1.75
                elif name=='memory':
                    good &= r['exit_code']==0 and json.loads((d/'memory.json').read_text())['status']=='ALLOCATION_REJECTED'
                elif name=='parent_interrupt':
                    child=json.loads((d/'grandchild.json').read_text())['identity'];good &= r['exit_code']==-9 and r['reason']==name and len(r['reaped'])==2 and proc(child['pid']) is None
                elif name=='checkpoint_interrupt':
                    good &= r['exit_code']==-9 and r['reason']==name and json.loads((d/'checkpoint.json').read_text())==seal(dict(sequence=0,status='PREVIOUS_COMMITTED')) and (d/'checkpoint.json.tmp').read_bytes()==b'{"payload":'
                elif name=='child_failure':
                    # The actual progression branch must withhold the successor sentinel.
                    if r['exit_code']==0:atomic(d/'successor.json',dict(started=True))
                    good &= r['exit_code']==17 and not (d/'successor.json').exists()
                row=dict(name=name,passed=bool(good),measurement=r)
            out['cases'].append(row);atomic(a.output/'progress.json',seal(out));print(name,'PASS' if row['passed'] else 'FAIL',flush=True)
        out['status']='PASS' if all(x['passed'] for x in out['cases']) else 'FAILED'
    except BaseException as e:
        out['status']='FAILED';out['exception']=dict(type=type(e).__name__,message=str(e));traceback.print_exc()
    finally:
        out['not_run']=[x for x in CASES if x not in [r['name'] for r in out['cases']]]
        out['wall_seconds']=time.monotonic()-start;u=resource.getrusage(resource.RUSAGE_SELF);out['guardian_cpu_seconds']=u.ru_utime+u.ru_stime
        out['total_cpu_seconds']=out['guardian_cpu_seconds']+sum(x.get('measurement',{}).get('child_cpu_seconds',0) for x in out['cases'])
        out['ended_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
        out['Q2']='ELIGIBLE_FOR_SEPARATE_PREREQUISITE_REVIEW' if out['status']=='PASS' else 'NOT_RUN_BLOCKED_BY_RC1'
        if out['wall_seconds']>90 or out['total_cpu_seconds']>30:out['status']='FAILED';out['Q2']='NOT_RUN_BLOCKED_BY_RC1'
        atomic(a.output/'final.json',seal(out));print('RC1',out['status'],flush=True)
    return 0 if out['status']=='PASS' else 1

if __name__=='__main__':sys.exit(main())
