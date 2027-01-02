"""Q2 r1: explicitly versioned completion using audited Q1 evidence; no fitting."""
from __future__ import annotations
import argparse, copy, datetime, json, math, os, pathlib, platform, resource, sys, time
from iv_b_rc1 import MIB, atomic, encoded, lock, prctl, proc, seal, sha, supervise, verify_sources

UNITS=['B1','B2','C']
class ProvenanceError(RuntimeError):pass
class NumericalError(RuntimeError):pass
class OptimizationBudgetExhausted(RuntimeError):pass

def require(ok,message):
    if not ok:raise ProvenanceError(message)

def specification(unit):
    if unit=='B1':
        x=[(f'FD/{j}',2e-6) for j in range(7)]+[('objective/reference',1e-7),('objective/refinement',1e-7)]
        for name in ['gradient/reference','gradient/refinement','moment/refinement','moment/identity','candidate/moment']:
            x += [(f'{name}/{j}',2e-6) for j in range(7)]
        return x+[('physical/objective',1e-7),('physical/chain',2e-6)]
    if unit=='B2':
        x=[('strict/-1',0),('strict/1',0)]
        for side in [0,1]:
            for k in range(4):
                x += [(f'band/{side}/{k}',0)]+[(f'projection/{side}/{k}/{sg}',0) for sg in [-1,1]]
        return x+[(f'invalid/{k}',0) for k in range(3)]+[('forced_budget',0)]
    return [(f'{name}/{check}',0) for name in ['missing','failed','source','protocol','tamper','numerical','budget','valid'] for check in ['disposition','no_followon']]

def validate_unit(envelope,unit,identity):
    require(isinstance(envelope,dict) and isinstance(envelope.get('payload'),dict),'unit missing payload')
    p=envelope['payload'];require(envelope.get('payload_sha256')==sha(encoded(p)),'unit payload digest')
    require(p.get('identity')==identity and p.get('unit')==unit and p.get('status')=='PASS' and p.get('failures')==[],'unit identity/status')
    checks=p.get('checks',[])
    require([(r['id'],r['limit']) for r in checks]==specification(unit),'exact assertion coverage')
    require(all(r['passed'] and math.isfinite(r['value']) and 0<=r['value']<=r['limit'] for r in checks),'unit numerical criteria')
    return p

def validate_composite(envelope,identity,reuse):
    require(isinstance(envelope,dict) and isinstance(envelope.get('payload'),dict),'composite missing payload')
    p=envelope['payload'];require(envelope.get('payload_sha256')==sha(encoded(p)),'composite digest')
    require(p.get('schema')=='Q2-COMPOSITE-r1' and p.get('status')=='PASS_TO_STUB_STAGE','composite status')
    require(p.get('identity')==identity and p.get('reuse')==reuse,'source/protocol/input/reuse mismatch')
    for unit in ['B1','B2']:validate_unit(p['units'][unit],unit,identity)
    require(p.get('pre_C_unique_checks')==3310,'composite completeness')
    return p

def load_composite(path,identity,reuse):
    require(path.is_file(),'missing prerequisite')
    return validate_composite(json.loads(path.read_bytes()),identity,reuse)

class Recorder:
    def __init__(self,unit,identity,d):
        self.d=d;self.out=dict(unit=unit,identity=identity,status='RUNNING',checks=[],failures=[],rows=[],
            candidate_objective_calls=0,candidate_joint_calls=0,legacy_objective_calls=0,reference_integrals=0,
            optimizer_starts=0,empirical_fits=0,bootstrap_replicates=0)
    def save(self):atomic(self.d/'progress.json',seal(self.out))
    def gate(self,key,value,limit,context=None):
        v=float(value);good=math.isfinite(v) and 0<=v<=limit
        row=dict(id=key,value=v if math.isfinite(v) else str(v),limit=limit,context=context,passed=bool(good));self.out['checks'].append(row)
        if not good:self.out['failures'].append(row);self.save();raise NumericalError(key)
    def vector(self,key,a,b,den):
        for j in range(len(b)):self.gate(f'{key}/{j}',abs(float(a[j])-float(b[j]))/float(den[j]),2e-6)


def verify_inputs(evidence,manifest):
    values={}
    for name,h in manifest['inputs'].items():
        raw=(evidence/name).read_bytes();require(sha(raw)==h,'input hash '+name);values[name]=json.loads(raw)
    for name in ['rc1-r1/final.json','rc1-m1-r1/final.json']:
        e=values[name];require(e==seal(e['payload']) and e['payload']['status']=='PASS','resource prerequisite')
    r=values['rc1-r1/final.json']['payload'];require(len(r['cases'])==8 and all(x['passed'] for x in r['cases']),'RC1 inventory')
    require(values['audit-r2/q1-saved-audit-r2.json']['status']=='PASS_SAVED_BYTES_AND_ARITHMETIC_ONLY','saved audit')
    require(values['audit-r2/q1-cache-assembly-r1.json']['status']=='PASS_SAVED_REFERENCE_ASSEMBLY_ONLY','cache audit')
    A=values['q1-archive/A.json'];B=values['q1-archive/B.json']
    require(A==seal(A['payload']) and B==seal(B['payload']),'historical payload digest')
    require(A['payload']['status']=='PASS' and B['payload']['status']=='TIMED_OUT','historical statuses retained')
    require(len(A['payload']['checks'])==2424 and len(B['payload']['checks'])==811 and B['payload']['completed_cases']==17,'historical coverage')
    require(all(x['passed'] for x in A['payload']['checks']+B['payload']['checks']),'historical numerical check')
    f=values['audit-r2/q2-reused-fixture.json'];require(sha(encoded(f['data']))==manifest['fixture_sha256'],'fixture identity')
    require(sha(encoded(f['folds']))==manifest['fold_sha256'],'fold identity')
    return values


def b1(rec,values):
    import numpy as np
    import scipy
    import iv_b_variance as vm
    import iv_b_production as old
    import validate_iv_b_q1 as q1
    require(dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)==dict(python='3.13.5',numpy='2.3.5',scipy='1.17.0'),'numerical versions')
    rec.out['versions'].update(numpy=np.__version__,scipy=scipy.__version__)
    q1.np=np
    X,d,c,ids=[np.asarray(x) for x in values['audit-r2/q2-reused-fixture.json']['data']]
    t=np.array([.3,.2,-.1,np.log(.4),1.2,np.log(.2),.16]);kind='L';weight='likelihood'
    cache=values['q1-archive/B.json']['payload']['reference_cache'][-1]
    require(cache['kind']==kind and cache['parameters']==t.tolist(),'cache parameter identity')
    mu,jac=q1.independent_mean(t,X,d,kind)
    for i,p in enumerate(cache['participants']):
        ix=ids==i;require(p['categories']==c[ix].tolist() and p['mu']==mu[ix].tolist(),'cache participant identity')
    meshes=[[p['resolutions'][j] for p in cache['participants']] for j in [0,1]]
    def obj(z):
        rec.out['candidate_objective_calls']+=1
        return vm.objective(z,X,d,c,ids,kind,weight,1e-12)
    val,g=obj(t);row=dict(kind=kind,variance=.16,weighting=weight,objective=val,gradient=g.tolist(),fd=[],status='RUNNING');rec.out['rows'].append(row);rec.save()
    for j in range(7):
        h=1e-6 if j==6 else 1e-5;e=np.zeros(7);e[j]=h
        plus=obj(t+e)[0];minus=obj(t-e)[0];fd=(plus-minus)/(2*h)
        row['fd'].append(fd);rec.gate(f'FD/{j}',abs(g[j]-fd)/(1+abs(fd)),2e-6);rec.save()
    refs=[q1.assemble(t,jac,ids,m,weight) for m in meshes]
    row['reference']=[dict(objective=a,gradient=b.tolist()) for a,b in refs];fv,fg=refs[-1];den=1+abs(fg)
    rec.gate('objective/reference',abs(val-fv),1e-7);rec.gate('objective/refinement',abs(refs[0][0]-fv),1e-7)
    rec.vector('gradient/reference',g,fg,den);rec.vector('gradient/refinement',refs[0][1],fg,den)
    moments=[q1.assemble(t,jac,ids,m,weight,'moment') for m in meshes]
    row['moment_reference']=[dict(objective=a,gradient=b.tolist()) for a,b in moments]
    rec.vector('moment/refinement',moments[0][1],moments[1][1],den);rec.vector('moment/identity',moments[1][1],fg,den);rec.vector('candidate/moment',g,moments[1][1],den)
    tt=t.copy();tt[-1]=math.sqrt(.16);rec.out['legacy_objective_calls']+=1;ov,og=old.objective(tt,X,d,c,ids,kind,weight,1e-12)
    row['tau_comparison']=dict(objective=ov,gradient=og.tolist())
    rec.gate('physical/objective',abs(val-ov),1e-7);rec.gate('physical/chain',abs(og[-1]-2*math.sqrt(.16)*g[-1])/(1+abs(og[-1])),2e-6)
    row['status']='PASS';rec.save()


def b2(rec,values):
    import numpy as np
    import scipy
    import iv_b_variance as vm
    require(dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)==dict(python='3.13.5',numpy='2.3.5',scipy='1.17.0'),'numerical versions')
    rec.out['versions'].update(numpy=np.__version__,scipy=scipy.__version__)
    for cc,s,sign in [(np.r_[np.zeros(7,int),np.full(7,190)],4.,-1),(np.full(14,90),.02,1)]:
        xx=np.ones((14,1));dd=np.tile(np.array([1,2,5,10,20,50,100])/100,2);ii=np.repeat([0,1],7)
        t=np.array([.9,np.log(s),0.,np.log(.2),0.]);rec.out['candidate_objective_calls']+=1;val,g=vm.objective(t,xx,dd,cc,ii,'H')
        rec.out['rows'].append(dict(sign=sign,objective=val,gradient=g.tolist()));rec.gate(f'strict/{sign}',0 if sign*g[-1]>0 else 1,0)
    band=vm.BOUNDARY_TAU;require(band==1e-7,'physical boundary band');box=vm.bounds(1)
    for side,cases in [(0,[(0.,True),(.25*band**2,True),(band**2,True),(4*band**2,False)]),
        (1,[((2-band)**2,True),((2-band/2)**2,True),((2-2*band)**2,False),(4.,True)])]:
        for k,(vv,want) in enumerate(cases):
            rec.gate(f'band/{side}/{k}',int(vm.boundary_band(vv)[side]!=want),0,[side,vv])
            for sg in [-1,1]:
                t=np.array([.9,np.log(.4),1.,np.log(.2),vv]);g=np.zeros(5);g[-1]=sg
                target=0. if want and (sg>0 if side==0 else sg<0) else 1.
                rec.gate(f'projection/{side}/{k}/{sg}',abs(vm.projected_gradient(t,g,box)-target),0,[side,vv,sg])
    for k,invalid in enumerate([-1.,float('nan'),4.1]):
        rec.out['candidate_joint_calls']+=1
        try:vm.joint([90],[.9],.4,invalid)
        except ValueError as exc:rec.gate(f'invalid/{k}',0,0,[str(invalid),str(exc)])
        else:rec.gate(f'invalid/{k}',1,0,str(invalid))
    rec.out['candidate_joint_calls']+=1
    try:vm.joint([90],[.9],.4,.1,max_evaluations=1)
    except ArithmeticError as exc:rec.gate('forced_budget',0,0,str(exc))
    else:rec.gate('forced_budget',1,0)
    rec.save()


def stage_c(rec,composite,identity,reuse):
    for name in ['missing','failed','source','protocol','tamper','numerical','budget','valid']:
        events=[];e=copy.deepcopy(composite)
        try:
            if name=='missing':load_composite(rec.d/'never-created.json',identity,reuse)
            elif name in ['failed','source','protocol','tamper']:
                if name=='failed':e['payload']['status']='FAILED'
                elif name=='source':e['payload']['identity']['source_manifest_sha256']='wrong'
                elif name=='protocol':e['payload']['identity']['protocol_sha256']='wrong'
                else:e['payload']['pre_C_unique_checks']=3309
                if name!='tamper':e=seal(e['payload'])
                validate_composite(e,identity,reuse)
            else:
                validate_composite(e,identity,reuse);events.extend(['AUDITED_REUSE','B1_PASS','B2_PASS','DUMMY_0'])
                if name=='numerical':raise NumericalError('injected numerical failure')
                if name=='budget':raise OptimizationBudgetExhausted('injected ordinary budget exhaustion')
                events.append('DUMMY_COMPLETED')
            disposition='VALID_PREREQUISITE' if name=='valid' else 'UNEXPECTED_ACCEPT'
        except ProvenanceError as exc:disposition='PROVENANCE_BLOCKED';events.append(str(exc))
        except NumericalError as exc:disposition='NUMERICAL_FATAL';events.append(str(exc))
        except OptimizationBudgetExhausted as exc:disposition='OPTIMIZATION_BUDGET_EXHAUSTED';events.append(str(exc))
        want='PROVENANCE_BLOCKED' if name in ['missing','failed','source','protocol','tamper'] else {'numerical':'NUMERICAL_FATAL','budget':'OPTIMIZATION_BUDGET_EXHAUSTED','valid':'VALID_PREREQUISITE'}[name]
        rec.out['rows'].append(dict(injection=name,events=events,disposition=disposition))
        rec.gate(f'{name}/disposition',int(disposition!=want),0);rec.gate(f'{name}/no_followon',int(name!='valid' and 'DUMMY_COMPLETED' in events),0);rec.save()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['manifest','evidence','output']:p.add_argument('--'+key,type=pathlib.Path,required=True)
    for key in ['manifest-sha256','source-commit']:p.add_argument('--'+key,required=True)
    a=p.parse_args();m=verify_sources(a.manifest,a.manifest_sha256);values=verify_inputs(a.evidence,m)
    require(platform.system()=='Linux' and platform.python_version()=='3.13.5','guardian environment')
    require(all(os.environ.get(k)=='1' for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']),'single thread')
    identity=dict(protocol='Q2-r1',source_commit=a.source_commit,source_manifest_sha256=a.manifest_sha256,
        protocol_sha256=m['files']['protocol-iv-b-completion-q2-r1.md'],input_bundle_sha256=sha(encoded(m['inputs'])))
    A=values['q1-archive/A.json']['payload'];B=values['q1-archive/B.json']['payload']
    reuse=dict(A_sha256=m['inputs']['q1-archive/A.json'],B_sha256=m['inputs']['q1-archive/B.json'],
        A_checks=2424,B_checks=810,B_completed_rows=17,B_original_status='TIMED_OUT',excluded_B_check_indices=[810],
        A_selected_digest=sha(encoded(A['checks'])),B_selected_digest=sha(encoded(B['checks'][:810])))
    prctl(36,1);a.output.mkdir();lock(a.output/'Q2-attempt.lock')
    resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_AS,(256*MIB,1024*MIB));resource.setrlimit(resource.RLIMIT_CPU,(5,12))
    initial=proc(os.getpid());require(initial['address_bytes']<256*MIB,'guardian initial address')
    begin=time.monotonic();units={};measurements=[]
    out=dict(identity=identity,reuse=reuse,attempt=1,status='RUNNING',units=units,measurements=measurements,
        guardian_initial=initial,guardian_limits=dict(cpu=[5,12],address=[256*MIB,1024*MIB]),
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),optimizer_starts=0,empirical_fits=0,
        bootstrap_replicates=0,run_id=None,job_id=None,historical_Q1='INCOMPLETE',candidate_release='NOT_RELEASED_FOR_FITTING')
    atomic(a.output/'start.json',seal(out));composite=None
    try:
        for unit,cpu,wall in [('B1',12,15.),('B2',6,9.),('C',2,5.)]:
            u=resource.getrusage(resource.RUSAGE_SELF)
            require(time.monotonic()-begin<37 and u.ru_utime+u.ru_stime+sum(x['child_cpu_seconds'] for x in measurements)<25,'campaign reserve')
            verify_sources(a.manifest,a.manifest_sha256);values=verify_inputs(a.evidence,m)
            for old_unit,envelope in units.items():validate_unit(envelope,old_unit,identity)
            if unit=='C':
                composite=seal(dict(schema='Q2-COMPOSITE-r1',status='PASS_TO_STUB_STAGE',identity=identity,reuse=reuse,units=units,pre_C_unique_checks=3310))
                validate_composite(composite,identity,reuse);atomic(a.output/'composite-before-C.json',composite)
            def worker(directory):
                verify_sources(a.manifest,a.manifest_sha256);v=verify_inputs(a.evidence,m)
                rec=Recorder(unit,identity,directory)
                rec.out['versions']=dict(python=platform.python_version(),kernel=platform.release())
                try:
                    if unit=='B1':b1(rec,v)
                    elif unit=='B2':b2(rec,v)
                    else:stage_c(rec,composite,identity,reuse)
                    rec.out['status']='PASS';validate_unit(seal(rec.out),unit,identity)
                except BaseException as exc:
                    rec.out['status']='FAILED';rec.out['exception']=dict(type=type(exc).__name__,message=str(exc))
                rec.out['final_identity']=proc(os.getpid());atomic(directory/'result.json',seal(rec.out))
                return 0 if rec.out['status']=='PASS' else 1
            r=supervise(worker,a.output/unit,cpu=cpu,wall=wall,memory=1024*MIB);measurements.append(r)
            require(r['exit_code']==0 and r['reason'] is None and not r['remaining_group'] and r['child_cpu_seconds']<=cpu and r['wall_seconds']<=wall,'unit exit/resource gate '+unit)
            e=json.loads((a.output/unit/'result.json').read_text());validate_unit(e,unit,identity)
            require(e['payload']['final_identity']['address_bytes']<1024*MIB and r['peak_group_address_bytes']<=1024*MIB,'worker address gate')
            require(proc(os.getpid())['address_bytes']<256*MIB,'guardian address gate')
            units[unit]=e;atomic(a.output/'progress.json',seal(out));print(unit,'PASS',len(e['payload']['checks']),flush=True)
        out['status']='PASS_FINITE_NUMERICAL_COMPLETION';out['unique_combined_checks']=3326;out['new_checks']=92
    except BaseException as exc:
        out['status']='INCOMPLETE';out['exception']=dict(type=type(exc).__name__,message=str(exc))
    out['not_run_or_not_accepted']=[u for u in UNITS if u not in units]
    u=resource.getrusage(resource.RUSAGE_SELF);out['guardian_cpu_seconds']=u.ru_utime+u.ru_stime
    out['total_cpu_seconds']=out['guardian_cpu_seconds']+sum(x['child_cpu_seconds'] for x in measurements)
    out['wall_seconds']=time.monotonic()-begin;out['guardian_final']=proc(os.getpid())
    if out['total_cpu_seconds']>30 or out['wall_seconds']>45:out['status']='INCOMPLETE';out['resource_budget_exceeded']=True
    out['ended_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();atomic(a.output/'final.json',seal(out));print('Q2',out['status'],flush=True)
    return 0 if out['status']=='PASS_FINITE_NUMERICAL_COMPLETION' else 1

if __name__=='__main__':sys.exit(main())
