"""Exploratory synthetic fixed-nuisance diagnostics; no optimization or acquisition."""
import argparse, datetime, hashlib, json, os, platform, resource, signal, sys, time
from pathlib import Path
import numpy as np
import scipy
from scipy.special import expit

BASE = 'c88e1f514c78c2b01eb437ed920a7d6c497a6e8b'
ZIP_HASH = '9f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32'
GRID = [0., .001, .01, .05, .1, .25, .5, 1., 2.]
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--archive-dir', type=Path, required=True)
    ap.add_argument('--archive-zip', type=Path, required=True)
    ap.add_argument('--source-commit', required=True)
    ap.add_argument('--output', type=Path, required=True)
    a = ap.parse_args(); begin = time.perf_counter()
    out = dict(base=BASE, source_commit=a.source_commit, synthetic_only=True,
        empirical_fits=0, new_optimizer_starts=0, amendment_activated=False,
        run_id=None, job_id=None, seed=20270101, fold_seed=2020,
        command=sys.argv, started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        versions=dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__),
        source_sha256={Path(__file__).name:sha(__file__)}, cases=[], checks=[], failures=[], status='RUNNING')
    def save():
        out['elapsed_seconds'] = time.perf_counter()-begin
        out['peak_rss_kib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        a.output.parent.mkdir(parents=True, exist_ok=True)
        a.output.write_text(json.dumps(out, indent=2, allow_nan=False)+'\n')
    def check(name, value, limit, context):
        good = bool(np.isfinite(value) and value <= limit)
        row = dict(name=name, value=float(value), limit=limit, context=context, passed=good)
        out['checks'].append(row)
        if not good: out['failures'].append(row)
    def alarm(*_): raise TimeoutError('40-second wall budget')
    signal.signal(signal.SIGALRM, alarm); signal.alarm(40)
    try:
        assert sha(a.archive_zip) == ZIP_HASH, 'ZIP checksum mismatch'
        manifest = json.loads((a.archive_dir/'manifest.json').read_text())
        for name, info in manifest['files'].items():
            assert sha(a.archive_dir/name) == info['sha256'], name
            assert (a.archive_dir/name).stat().st_size == info['bytes'], name
        out['archive_manifest_verified'] = True; out['archive_zip_sha256'] = ZIP_HASH
        sys.path.insert(0, str(a.archive_dir.resolve()))
        import iv_b_production as p
        from validate_iv_b_production import synthetic, folds, reference, digest
        for name in ['iv_b_production.py','validate_iv_b_production.py','verify_iv_b_fit_reference.py']:
            out['source_sha256'][name] = sha(a.archive_dir/name)
        old = json.loads((a.archive_dir/'production.json').read_text())
        X,d,c,ids = synthetic(); f = folds(ids)
        out['input_sha256'] = digest([v.tolist() for v in [X,d,c,ids]])
        out['fold_sha256'] = digest(f.tolist())
        assert out['input_sha256'] == old['input_sha256'], 'generator hash'
        assert out['fold_sha256'] == old['fold_sha256'], 'fold hash'
        out['archived_starts'] = [dict(kind=q['kind'],fold=q['fold'],selected=q['selected'],starts=q['starts'],test_scores=q['test_scores']) for q in old['fits']]
        cases = []
        for row in old['fits']:
            t = np.array(row['starts'][row['selected']]['parameters'])
            if t[-1] == 0:
                ix = f != row['fold']
                cases.append((f"PR50-{row['kind']}-{row['fold']}",row['kind'],t,[v[ix] for v in [X,d,c,ids]]))
        assert len(cases) == 7, 'unexpected boundary count'
        for kind in ['H','L']:
            for label,scale,cc in [('E',4.,np.r_[np.zeros(7,int),np.full(7,190)]),('C',.02,np.full(14,90))]:
                cases.append((label+'-'+kind,kind,np.array([.9,np.log(scale),0.,np.log(.2),0.]),
                    [np.ones((14,1)),np.tile(np.array([1,2,5,10,20,50,100])/100,2),cc,np.repeat([0,1],7)]))
        def curvature(t,xx,dd,cc,ii,kind):
            mu,_ = p.mean_jacobian(t,xx,dd,kind); s = np.exp(t[xx.shape[1]])
            y = np.searchsorted(p.CATEGORIES,cc); aa=((y-1)*.2-mu)/s; bb=(y*.2-mu)/s
            sa,sb=expit(aa),expit(-bb)
            h=-(sa*(1-sa)+sb*(1-sb))/s**2
            h[y==0]=-(sb*(1-sb))[y==0]/s**2
            h[y==10]=-(sa*(1-sa))[y==10]/s**2
            score=p.observations(cc,mu,s,[0.],0.)[1][0]
            return float(-sum((score[ii==i].sum()**2+h[ii==i].sum())/(len(np.unique(ii))*sum(ii==i)) for i in np.unique(ii)))
        def ref_objective(t,xx,dd,cc,ii,kind,step):
            mu,_=p.mean_jacobian(t,xx,dd,kind); n=len(np.unique(ii)); pp=xx.shape[1]
            return float(-sum(reference(cc[ii==i],mu[ii==i],np.exp(t[pp]),t[-1],step)[0]/(n*sum(ii==i)) for i in np.unique(ii))+.005*np.sum(t[1:pp]**2))
        for name,kind,t,data in cases:
            row=dict(name=name,kind=kind,parameters=t.tolist(),input_sha256=digest([v.tolist() for v in data]),slice=[])
            out['cases'].append(row)
            value,g=p.objective(t,*data,kind,tol=1e-12); cur=curvature(t,*data,kind)
            row.update(zero_objective=value,zero_gradient=g.tolist(),projected_gradient=p.projected_gradient(t,g,p.bounds(data[0].shape[1])),tau_curvature=cur,variance_derivative=cur/2)
            for tau in GRID:
                z=t.copy();z[-1]=tau; v,gg=p.objective(z,*data,kind,tol=1e-12)
                point=dict(tau=tau,objective=v,delta=v-value,tau_gradient=float(gg[-1]))
                if tau in [.001,.01]:
                    point.update(fd_curvature=2*(v-value)/tau**2,gradient_curvature=float(gg[-1]/tau))
                    if tau==.001:
                        for key in ['fd_curvature','gradient_curvature']:
                            check(key,abs(point[key]-cur)/(1+abs(cur)),1e-3,name)
                if tau in [0.,.1,2.]:
                    refs=[ref_objective(z,*data,kind,step) for step in [.03125,.015625]]
                    point['references']=refs
                    check('candidate_reference',abs(v-refs[1]),1e-7,[name,tau])
                    check('reference_refinement',abs(refs[0]-refs[1]),1e-7,[name,tau])
                row['slice'].append(point)
            row['best_grid_tau']=min(row['slice'],key=lambda x:x['objective'])['tau']
            row['best_grid_delta']=min(q['delta'] for q in row['slice'])
            if name.startswith('E-'): check('negative_control_curvature',max(0.,cur),0.,name)
            if name.startswith('C-'): check('positive_control_curvature',max(0.,-cur),0.,name)
            print('CASE',name,'curvature',cur,'best_delta',row['best_grid_delta'],flush=True)
            save()
            if out['failures']: raise ArithmeticError('predeclared numerical gate failed; no further cases executed')
            if out['peak_rss_kib'] > 512*1024: raise MemoryError('512MiB RSS ceiling exceeded')
        out['geometry']=[]
        for kind in ['H','L']:
            for amp in [0.,1.,6.]:
                for radius in [.001,.2,10.]:
                    t=np.array([.9,np.log(.4),amp,np.log(radius),0.])
                    _,j=p.mean_jacobian(t,np.ones((7,1)),np.array([1,2,5,10,20,50,100])/100,kind)
                    j=j[:,[0,2,3]];sv=np.linalg.svd(j,compute_uv=False);norm=np.linalg.norm(j,axis=0)
                    out['geometry'].append(dict(kind=kind,amplitude=amp,radius=radius,singular_values=sv.tolist(),rank=int(np.linalg.matrix_rank(j)),column_cosines=[[float(j[:,a]@j[:,b]/(norm[a]*norm[b])) if norm[a]*norm[b]>0 else None for b in range(3)] for a in range(3)]))
        out['score_contrasts']=[]
        for k in range(5):
            h=next(q for q in old['fits'] if q['kind']=='H' and q['fold']==k)
            l=next(q for q in old['fits'] if q['kind']=='L' and q['fold']==k)
            out['score_contrasts'].append(dict(fold=k,test_tasks=int(sum(f==k)),test_participants=int(len(np.unique(ids[f==k]))),L_minus_H={key:l['test_scores'][key]-h['test_scores'][key] for key in h['test_scores']}))
        out['aggregate_score_contrasts']={key:float(np.average([q['L_minus_H'][key] for q in out['score_contrasts']],weights=[q['test_participants'] if key.endswith('participant') else q['test_tasks'] for q in out['score_contrasts']])) for key in old['fits'][0]['test_scores']}
        out['binary_score_example']={name:dict(probabilities=prob,marginal_loss=float(-np.log(prob[1]+prob[3])),joint_per_task=float(-np.log(prob[3])/2)) for name,prob in [('A',[.09,.21,.21,.49]),('B',[.44,.01,.01,.54])]}
        out['status']='COMPLETED'
    except BaseException as e:
        out['status']='TIMED_OUT' if isinstance(e,TimeoutError) else 'FAILED'
        out['exception']=repr(e); print(out['status'],repr(e),flush=True)
    finally:
        signal.alarm(0);out['ended_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();save()
    print('STATUS',out['status'],'seconds',out['elapsed_seconds'],'checks',len(out['checks']),'failures',len(out['failures']),flush=True)
    return 0 if out['status']=='COMPLETED' and not out['failures'] else 1
if __name__=='__main__': sys.exit(main())
