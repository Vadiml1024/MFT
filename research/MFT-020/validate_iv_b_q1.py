"""Authorized Q1 numerical stages A/B/C only. No fitting stage or network I/O."""
from __future__ import annotations
import argparse, copy, datetime as dt, hashlib, json, math, os, platform
from pathlib import Path
import resource, signal, sys, time, zipfile

BASE = '9af20f097206e4157a6bae77fdbc6e3d9129b013'
PROTOCOL = 'protocol-iv-b-variance-qualification-q1.md'
ZIP_SHA = '9f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32'
CANDIDATE_SHA = '83e275a2622befb5a2f20d64f8e2d87aebdd0b8681b9497679d8d344c54bfeba'
CASES = [dict(n=n,pattern=p,c=[0]*n if p==0 else [0,190,10,170,90,30,150][:n],
    mu=[13.]*n if p==0 else [8. if i%2==0 else -8. for i in range(n)],s=s,v=v)
    for n in [1,7] for p in [0,1] for s in [.02,4.] for v in [0.,1e-16,1e-12,1e-8,.01,4.]]

class ProvenanceError(RuntimeError): pass
class StageTimeout(RuntimeError): pass
class OptimizationBudgetExhausted(RuntimeError): pass

def encoded(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def digest(x): return sha(encoded(x))
def require(ok, message):
    if not ok: raise ProvenanceError(message)

def prerequisite(envelope, expected, stage):
    require(isinstance(envelope,dict) and 'payload' in envelope,'missing payload')
    p = envelope['payload']
    require(envelope.get('payload_sha256')==digest(p),'payload digest')
    for key in ['source_commit','source_bundle','protocol_sha256','input_sha256']:
        require(p.get(key)==expected[key], 'prerequisite '+key)
    require(p.get('stage')==stage and p.get('status')=='PASS' and p.get('failures')==[], 'prerequisite status')
    require(p.get('completed_cases')=={'A':48,'B':18}[stage], 'prerequisite incomplete')
    require(bool(p.get('checks')) and all(x['passed'] for x in p['checks']), 'prerequisite checks')
    return p

def load_prerequisite(path, expected, stage):
    require(path.is_file() and path.with_suffix('.sha256').is_file(), 'missing prerequisite')
    raw=path.read_bytes()
    require(sha(raw)==path.with_suffix('.sha256').read_text().strip(),'whole-file receipt')
    envelope=json.loads(raw); prerequisite(envelope,expected,stage)
    return envelope

class Recorder:
    def __init__(self, args):
        self.args=args; self.start=time.perf_counter(); self.out=dict(stage=args.stage,attempt=1,status='RUNNING',
            base=BASE,source_commit=args.source_commit,started_utc=dt.datetime.now(dt.timezone.utc).isoformat(),
            command=sys.argv,run_id=None,job_id=None,optimizer_starts=0,empirical_fits=0,bootstrap_replicates=0,
            checks=[],failures=[],rows=[],completed_cases=0,seed=20270101,fold_seed=2020,
            limits=dict(internal_wall=40,external_wall=43,cpu=40,address_bytes=1024**3),
            counts=dict(candidate_joint_calls=0,candidate_objective_calls=0,reference_integrals=0,reference_nodes=0))
    def save(self):
        u=resource.getrusage(resource.RUSAGE_SELF)
        self.out.update(elapsed_seconds=time.perf_counter()-self.start,peak_rss_kib=u.ru_maxrss,
            user_cpu_seconds=u.ru_utime,system_cpu_seconds=u.ru_stime)
        path=self.args.output_dir/(self.args.stage+'-progress.json')
        tmp=path.with_suffix('.tmp'); tmp.write_bytes(encoded(self.out)); tmp.replace(path)
    def gate(self,name,value,limit,context=None,strict=False):
        value=float(value); ok=math.isfinite(value) and (value<limit if strict else value<=limit)
        row=dict(name=name,value=value if math.isfinite(value) else str(value),limit=limit,
            context=context,strict=strict,passed=bool(ok)); self.out['checks'].append(row)
        if not ok:
            self.out['failures'].append(row); self.save(); raise NumericalError(name)
    def vector(self,name,a,b,context,den=None):
        d=1+np.abs(b) if den is None else den
        for j,e in enumerate(np.abs(np.asarray(a)-b)/d): self.gate(name,e,2e-6,[context,j])
    def tail(self,r,where):
        self.gate('reference_mass_tail',r['tail_mass'],1e-12,where,True)
        self.gate('reference_heat_tail',max(r['heat_tail']),1e-10,where,True)
        if r['moment_tail'] is not None: self.gate('reference_moment_tail',max(r['moment_tail']),1e-10,where,True)
    def finish(self):
        self.out['ended_utc']=dt.datetime.now(dt.timezone.utc).isoformat(); self.save()
        raw=encoded(dict(payload=self.out,payload_sha256=digest(self.out)))+b'\n'
        path=self.args.output_dir/(self.args.stage+'.json')
        with path.open('xb') as f: f.write(raw)
        with path.with_suffix('.sha256').open('x') as f: f.write(sha(raw)+'\n')
        path.chmod(0o444); path.with_suffix('.sha256').chmod(0o444)
        print('FINAL',self.args.stage,self.out['status'],len(self.out['checks']),len(self.out['failures']),flush=True)

def ref_resolution(rec,ref,step,where):
    r=ref.evaluate(step)
    rec.out['counts']['reference_integrals']+=1; rec.out['counts']['reference_nodes']+=r['nodes']
    rec.out['last_reference']=dict(context=where,result=r)
    rec.tail(r,where)
    return r

def stage_a(rec):
    for index,case in enumerate(CASES):
        row=dict(index=index,case=case,candidates=[],references=[],status='RUNNING'); rec.out['rows'].append(row)
        for tol in [1e-10,1e-12]:
            rec.out['counts']['candidate_joint_calls']+=1
            q=vm.joint(case['c'],case['mu'],case['s'],case['v'],tol)
            row['candidates'].append(dict(tol=tol,logp=q.logp,gradient=q.gradient.tolist(),
                evaluations=q.evaluations,tail_mass=q.tail_mass,tail_gradient=q.tail_gradient,estimated_error=q.relative_error))
            rec.gate('candidate_mass_tail',q.tail_mass,1e-12,[index,tol],True)
            rec.gate('candidate_score_tail',q.tail_gradient,1e-10,[index,tol],True)
        ref=Reference(case['c'],case['mu'],case['s'],case['v'])
        row['mode']=dict(value=ref.mode,evaluations=ref.mode_evaluations,peak=ref.peak)
        for step in STEPS:
            r=ref_resolution(rec,ref,step,[index,step]); row['references'].append(r); rec.save()
        fine,prior=row['references'][-1],row['references'][-2]; den=1+np.abs(fine['heat'])
        row['adjacent']=[]
        for a,b in zip(row['references'],row['references'][1:]):
            item=dict(coarse=a['panel_width'],fine=b['panel_width'],log_signed=a['logp']-b['logp'])
            for key in ['heat','moment']:
                if a[key] is not None:
                    delta=np.asarray(a[key])-b[key]; item[key+'_signed']=delta.tolist(); item[key+'_scaled']=(abs(delta)/den).tolist()
            item['over_tolerance']=bool(abs(item['log_signed'])>1e-7 or
                max(item['heat_scaled']+item.get('moment_scaled',[]))>2e-6)
            row['adjacent'].append(item)
        for cand in row['candidates']:
            rec.gate('candidate_reference_log',abs(cand['logp']-fine['logp']),1e-7,index)
            rec.vector('candidate_reference_gradient',cand['gradient'],fine['heat'],index,den)
        rec.gate('candidate_log_refinement',abs(row['candidates'][0]['logp']-row['candidates'][1]['logp']),1e-7,index)
        rec.vector('candidate_gradient_refinement',row['candidates'][0]['gradient'],row['candidates'][1]['gradient'],index,den)
        rec.gate('reference_log_refinement',abs(prior['logp']-fine['logp']),1e-7,index)
        rec.vector('reference_heat_refinement',prior['heat'],fine['heat'],index,den)
        if fine['moment'] is not None:
            rec.vector('reference_moment_refinement',prior['moment'],fine['moment'],index,den)
            rec.vector('reference_identity',fine['moment'],fine['heat'],index,den)
            for cand in row['candidates']: rec.vector('candidate_moment',cand['gradient'],fine['moment'],index,den)
        if case['v']==0:
            lf,sc,_,_=ref.parts([0.]); nested=float(lf[0]+LOGN)
            row['zero_limit']=dict(logp=nested,gradient=sc[0].tolist())
            rec.gate('zero_nesting',abs(row['candidates'][0]['logp']-nested),1e-12,index)
            rec.vector('zero_heat_limit',row['candidates'][0]['gradient'],sc[0],index)
        row['status']='PASS'; rec.out['completed_cases']+=1; rec.save()
        print('A CASE',index,'PASS',flush=True)

def independent_mean(t,X,d,kind):
    exponent=1 if kind=='H' else 2; u=(d/math.exp(t[5]))**exponent; k=1/(1+u)
    mu=X@t[:3]+t[4]*k; jac=np.zeros((len(d),7)); jac[:,:3]=X; jac[:,4]=k; jac[:,5]=t[4]*exponent*u/(1+u)**2
    return mu,jac

def assemble(t,jac,ids,refs,weight,identity='heat'):
    loss=0.; g=np.zeros(7)
    for i,r in enumerate(refs):
        ix=ids==i; sc=np.asarray(r[identity]); n=int(sum(ix))
        w=1/(10*n) if weight=='participant' else 1/len(ids) if weight=='task' else 1.
        z=jac[ix].T@sc[:-2]; z[3]+=sc[-2]; z[-1]+=sc[-1]
        loss-=w*r['logp']; g-=w*z
    loss+=.005*np.sum(t[1:3]**2); g[1:3]+=.01*t[1:3]
    return float(loss),g

def stage_b(rec,data):
    X,d,c,ids=data; rec.out['reference_cache']=[]
    def obj(t,kind,weight='participant'):
        rec.out['counts']['candidate_objective_calls']+=1
        return vm.objective(t,X,d,c,ids,kind,weight,1e-12)
    for kind in ['H','L']:
        for vv in [0.,1e-14,.16]:
            t=np.array([.3,.2,-.1,np.log(.4),1.2,np.log(.2),vv])
            mu,jac=independent_mean(t,X,d,kind)
            cache=dict(kind=kind,parameters=t.tolist(),participants=[]); rec.out['reference_cache'].append(cache)
            for i in range(10):
                ix=ids==i; r=Reference(c[ix],mu[ix],math.exp(t[3]),vv)
                part=dict(participant=i,mu=mu[ix].tolist(),categories=c[ix].tolist(),resolutions=[])
                cache['participants'].append(part)
                for step in STEPS[-2:]:
                    part['resolutions'].append(ref_resolution(rec,r,step,[kind,vv,i,step])); rec.save()
            meshes=[[p['resolutions'][j] for p in cache['participants']] for j in [0,1]]
            for weight in ['participant','task','likelihood']:
                context=[kind,vv,weight]; val,g=obj(t,kind,weight)
                row=dict(kind=kind,variance=vv,weighting=weight,objective=val,gradient=g.tolist(),fd=[],status='RUNNING')
                rec.out['rows'].append(row)
                for j in range(7):
                    h=1e-6 if j==6 else 1e-5; e=np.zeros(7); e[j]=h
                    plus=obj(t+e,kind,weight)[0]
                    second=obj(t+2*e,kind,weight)[0] if j==6 and vv<h else obj(t-e,kind,weight)[0]
                    fd=(-3*val+4*plus-second)/(2*h) if j==6 and vv<h else (plus-second)/(2*h)
                    row['fd'].append(fd); rec.gate('full_objective_FD',abs(g[j]-fd)/(1+abs(fd)),2e-6,[context,j])
                references=[assemble(t,jac,ids,m,weight) for m in meshes]
                row['reference']=[dict(objective=a,gradient=b.tolist()) for a,b in references]
                fv,fg=references[-1]; den=1+abs(fg)
                rec.gate('full_objective_reference',abs(val-fv),1e-7,context)
                rec.gate('full_objective_refinement',abs(references[0][0]-fv),1e-7,context)
                rec.vector('full_gradient_reference',g,fg,context,den)
                rec.vector('full_gradient_refinement',references[0][1],fg,context,den)
                if vv==.16:
                    moments=[assemble(t,jac,ids,m,weight,'moment') for m in meshes]
                    row['moment_reference']=[dict(objective=a,gradient=b.tolist()) for a,b in moments]
                    rec.vector('full_moment_refinement',moments[0][1],moments[1][1],context,den)
                    rec.vector('full_moment_identity',moments[1][1],fg,context,den)
                    rec.vector('full_candidate_moment',g,moments[1][1],context,den)
                tt=t.copy(); tt[-1]=math.sqrt(vv); ov,og=old.objective(tt,X,d,c,ids,kind,weight,1e-12)
                row['tau_comparison']=dict(objective=ov,gradient=og.tolist())
                rec.gate('same_physical_objective',abs(val-ov),1e-7,context)
                rec.gate('tau_chain',abs(og[-1]-2*math.sqrt(vv)*g[-1])/(1+abs(og[-1])),2e-6,context)
                row['status']='PASS'; rec.out['completed_cases']+=1; rec.save(); print('B',context,'PASS',flush=True)
    rec.out['controls']=[]
    for cc,s,sign in [(np.r_[np.zeros(7,int),np.full(7,190)],4.,-1),(np.full(14,90),.02,1)]:
        xx=np.ones((14,1)); dd=np.tile(np.array([1,2,5,10,20,50,100])/100,2); ii=np.repeat([0,1],7)
        t=np.array([.9,np.log(s),0.,np.log(.2),0.]); val,g=vm.objective(t,xx,dd,cc,ii,'H')
        rec.out['counts']['candidate_objective_calls']+=1
        rec.out['controls'].append(dict(sign=sign,objective=val,gradient=g.tolist()))
        rec.gate('strict_control_sign',0 if sign*g[-1]>0 else 1,0,sign)
    band=vm.BOUNDARY_TAU; box=vm.bounds(1)
    for side,cases in [(0,[(0.,True),(.25*band**2,True),(band**2,True),(4*band**2,False)]),
                       (1,[((2-band)**2,True),((2-band/2)**2,True),((2-2*band)**2,False),(4.,True)])]:
        for vv,want in cases:
            rec.gate('band_endpoint',int(vm.boundary_band(vv)[side]!=want),0,[side,vv])
            for sg in [-1.,1.]:
                t=np.array([.9,np.log(.4),1.,np.log(.2),vv]); g=np.zeros(5); g[-1]=sg
                target=0. if want and (sg>0 if side==0 else sg<0) else 1.
                rec.gate('band_projection',abs(vm.projected_gradient(t,g,box)-target),0,[side,vv,sg])
    for invalid in [-1.,float('nan'),4.1]:
        try: vm.joint([90],[.9],.4,invalid)
        except ValueError as e: rec.gate('invalid_variance',0,0,[str(invalid),str(e)])
        else: rec.gate('invalid_variance',1,0,str(invalid))
    try: vm.joint([90],[.9],.4,.1,max_evaluations=1)
    except ArithmeticError as e: rec.gate('forced_budget_rejection',0,0,str(e))
    else: rec.gate('forced_budget_rejection',1,0)

def stage_c(rec,inputs):
    base=inputs['A']; expected=rec.out
    for name in ['missing','failed','source','protocol','tamper','numerical','budget','valid']:
        events=[]; row=dict(injection=name,events=events); rec.out['rows'].append(row)
        try:
            if name=='missing': load_prerequisite(rec.args.output_dir/'never-created.json',expected,'A')
            elif name in ['failed','source','protocol','tamper']:
                e=copy.deepcopy(base)
                if name=='failed': e['payload']['status']='FAILED'
                elif name=='source': e['payload']['source_bundle']='wrong'
                elif name=='protocol': e['payload']['protocol_sha256']='wrong'
                else: e['payload']['completed_cases']=47
                if name!='tamper': e['payload_sha256']=digest(e['payload'])
                prerequisite(e,expected,'A')
            else:
                for st in ['A','B']: prerequisite(inputs[st],expected,st); events.append(st+'_PASS')
                events.append('DUMMY_0')
                if name=='numerical': raise NumericalError('injected numerical failure')
                if name=='budget': raise OptimizationBudgetExhausted('injected ordinary budget exhaustion')
                events.append('DUMMY_COMPLETED')
            disposition='VALID_PREREQUISITE' if name=='valid' else 'UNEXPECTED_ACCEPT'
        except ProvenanceError as e: disposition='PROVENANCE_BLOCKED'; events.append(str(e))
        except NumericalError as e: disposition='NUMERICAL_FATAL'; events.append(str(e))
        except OptimizationBudgetExhausted as e: disposition='OPTIMIZATION_BUDGET_EXHAUSTED'; events.append(str(e))
        want='PROVENANCE_BLOCKED' if name in ['missing','failed','source','protocol','tamper'] else {
            'numerical':'NUMERICAL_FATAL','budget':'OPTIMIZATION_BUDGET_EXHAUSTED','valid':'VALID_PREREQUISITE'}[name]
        row['disposition']=disposition
        rec.gate('injection_disposition',int(disposition!=want),0,name)
        rec.gate('injection_no_forbidden_followon',int(name!='valid' and 'DUMMY_COMPLETED' in events),0,name)
        row['status']='PASS'; rec.out['completed_cases']+=1; rec.save()

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--stage',choices=['A','B','C'],required=True)
    ap.add_argument('--source-commit',required=True); ap.add_argument('--manifest-sha256',required=True)
    ap.add_argument('--archive-zip',type=Path,required=True); ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args(); args.output_dir.mkdir(exist_ok=True,parents=True)
    with (args.output_dir/(args.stage+'-attempt.lock')).open('x') as f: f.write('one authorized attempt\n')
    require(not (args.output_dir/(args.stage+'.json')).exists(),'one attempt only: final record exists')
    rec=Recorder(args)
    resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3)); resource.setrlimit(resource.RLIMIT_CPU,(40,40))
    def alarm(*_): raise StageTimeout('40-second internal wall budget')
    signal.signal(signal.SIGALRM,alarm); signal.alarm(40)
    try:
        root=Path(__file__).parent
        raw=(root/'q1-source-manifest.json').read_bytes()
        require(sha(raw)==args.manifest_sha256,'source manifest checksum')
        manifest=json.loads(raw)
        for name,value in manifest['files'].items(): require(sha((root/name).read_bytes())==value,'source hash '+name)
        require(sha((root/'iv_b_variance.py').read_bytes())==CANDIDATE_SHA,'unchanged candidate')
        rec.out['source_hashes']=manifest['files']; rec.out['source_bundle']=digest(manifest['files'])
        rec.out['protocol_sha256']=sha((root/PROTOCOL).read_bytes())
        threads={k:os.environ.get(k) for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']}
        require(all(v=='1' for v in threads.values()),'single thread'); rec.out['threads']=threads
        require(sha(args.archive_zip.read_bytes())==ZIP_SHA,'PR50 archive SHA')
        with zipfile.ZipFile(args.archive_zip) as z:
            m=json.loads(z.read('manifest.json'))
            for name,info in m['files'].items():
                b=z.read(name); require(len(b)==info['bytes'] and sha(b)==info['sha256'],'PR50 payload '+name)
            previous=json.loads(z.read('production.json'))
        rec.out['PR50_archive_sha256']=ZIP_SHA; rec.out['PR50_manifest_verified']=True
        global np, vm, old, Reference, NumericalError, STEPS, LOGN
        import numpy as np
        import scipy
        import iv_b_variance as vm
        import iv_b_production as old
        from iv_b_q1_reference import Reference, NumericalError, STEPS, LOGN
        from validate_iv_b_production import synthetic,folds,digest as old_digest
        data=synthetic(); f=folds(data[3]); fixture=old_digest([a.tolist() for a in data]); fold=old_digest(f.tolist())
        require(fixture==previous['input_sha256'] and fold==previous['fold_sha256'],'fixture/fold hashes')
        rec.out.update(fixture_sha256=fixture,fold_sha256=fold,grid_sha256=digest(CASES),
            input_sha256=digest(dict(grid=CASES,fixture=fixture,fold=fold)),
            versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__))
        priors={}
        for st in (['A'] if args.stage=='B' else ['A','B'] if args.stage=='C' else []):
            priors[st]=load_prerequisite(args.output_dir/(st+'.json'),rec.out,st)
        rec.out['prerequisite_receipts']={st:(args.output_dir/(st+'.sha256')).read_text().strip() for st in priors}
        rec.save()
        if args.stage=='A': stage_a(rec)
        elif args.stage=='B': stage_b(rec,data)
        else: stage_c(rec,priors)
        require(rec.out['completed_cases']=={'A':48,'B':18,'C':8}[args.stage],'complete stage count')
        rec.out['status']='PASS'
    except BaseException as e:
        rec.out['status']='TIMED_OUT' if isinstance(e,StageTimeout) else 'FAILED'
        rec.out['exception']=dict(type=type(e).__name__,message=str(e))
        if not rec.out['failures']: rec.out['failures'].append(dict(name='exception',type=type(e).__name__,message=str(e)))
        print('STOP',args.stage,type(e).__name__,str(e),flush=True)
    finally:
        signal.alarm(0); rec.finish()
    return 0 if rec.out['status']=='PASS' else 1

if __name__=='__main__': sys.exit(main())
