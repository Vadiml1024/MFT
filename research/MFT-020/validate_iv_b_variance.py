"""One predeclared synthetic stage per process. No empirical reader or network I/O."""
from __future__ import annotations
import argparse, datetime, hashlib, json, math, os, platform, resource, signal, sys, time
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import minimize, minimize_scalar
from scipy.special import expit
import iv_b_variance as vmod

BASE = '9a9ff4be3ada3f66dee8fca41508738184969ffb'
ZIP_SHA = '9f9776b9bd6421a8ef99881d8b207e66f8ae9a35bfe33d849c29226beded8b32'
GRID = [0., .001, .01, .05, .1, .25, .5, 1., 2.]
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def reference(c, mu, s, v, step=.015625):
    """Independent rule/mode/probability algebra; same model and binary64 libraries."""
    tau = math.sqrt(v); c, mu = np.array(c), np.array(mu)
    y = np.searchsorted(vmod.CATEGORIES, c)
    def parts(z):
        z=np.atleast_1d(z);m=mu[None,:]+tau*z[:,None]
        a=((y-1)*.2-m)/s;b=(y*.2-m)/s;gap=.2/s
        lp=a+np.log(np.expm1(gap))-np.logaddexp(0,a)-np.logaddexp(0,b)
        dm=(expit(a)+expit(b)-1)/s
        ds=a*expit(a)-b*expit(-b)-gap/np.expm1(gap)
        ea,eb=np.exp(-np.abs(a)),np.exp(-np.abs(b))
        ha,hb=ea/(1+ea)**2,eb/(1+eb)**2
        h=-(ha+hb)/s**2
        lo,hi=y==0,y==10
        lp[:,lo]=-np.logaddexp(0,-b[:,lo]);dm[:,lo]=-expit(-b[:,lo])/s;ds[:,lo]=-b[:,lo]*expit(-b[:,lo]);h[:,lo]=-hb[:,lo]/s**2
        lp[:,hi]=-np.logaddexp(0,a[:,hi]);dm[:,hi]=expit(a[:,hi])/s;ds[:,hi]=a[:,hi]*expit(a[:,hi]);h[:,hi]=-ha[:,hi]/s**2
        return lp.sum(axis=1)-z*z/2-vmod.LOG_NORMAL,np.column_stack((dm,ds.sum(axis=1),.5*(dm.sum(axis=1)**2+h.sum(axis=1))))
    bound=len(c)*tau/s+1
    opt=minimize_scalar(lambda z:-parts([z])[0][0],bounds=(-bound,bound),method='bounded',options={'xatol':1e-12,'maxiter':300})
    if not opt.success: raise ArithmeticError('reference mode search failed')
    mode=float(opt.x);peak=parts([mode])[0][0]
    nodes=np.array([-.9602898564975363,-.7966664774136267,-.5255324099163290,-.1834346424956498,.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363])
    weights=np.array([.1012285362903763,.2223810344533745,.3137066458778873,.3626837833783620,.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763])
    n=int(np.ceil(24/step));half=12/n
    z=(mode-12+(np.arange(n)+.5)*24/n)[:,None]+half*nodes
    lf,sc=parts(z.ravel());w=np.tile(weights*half,n)*np.exp(lf-peak)
    return float(peak+np.log(w.sum())),(w@sc)/w.sum()


def ref_objective(t, X, d, c, ids, kind, weighting='participant', step=.015625):
    mu,jac=vmod.mean_jacobian(t,X,d,kind);p=X.shape[1];unique=np.unique(ids)
    value=0.;g=np.zeros(len(t))
    for i in unique:
        ix=ids==i;lp,sc=reference(c[ix],mu[ix],np.exp(t[p]),t[-1],step)
        w=1/(len(unique)*sum(ix)) if weighting=='participant' else 1/len(c) if weighting=='task' else 1.
        gg=jac[ix].T@sc[:-2];gg[p]+=sc[-2];gg[-1]+=sc[-1]
        value-=w*lp;g-=w*gg
    value+=.005*np.sum(t[1:p]**2);g[1:p]+=.01*t[1:p]
    return float(value),g


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',choices=['numerics','objective','H1','H2','L1'],required=True)
    ap.add_argument('--archive-dir',type=Path,required=True)
    ap.add_argument('--archive-zip',type=Path,required=True)
    ap.add_argument('--source-commit',required=True)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();begin=time.perf_counter()
    resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
    resource.setrlimit(resource.RLIMIT_CPU,(40,40))
    out=dict(base=BASE,source_commit=args.source_commit,stage=args.stage,attempt=1,status='RUNNING',
        started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),command=sys.argv,
        versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
        seed=20270101,fold_seed=2020,synthetic_only=True,empirical_fits=0,run_id=None,job_id=None,
        new_starts=0,checks=[],failures=[],rows=[],source_sha256={},threads={k:os.environ.get(k) for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']})
    def save():
        out['elapsed_seconds']=time.perf_counter()-begin
        out['peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        args.output.parent.mkdir(exist_ok=True,parents=True)
        args.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    def check(name,error,limit,context=None):
        good=bool(np.isfinite(error) and error<=limit)
        row=dict(name=name,error=float(error) if np.isfinite(error) else str(error),limit=limit,context=context,passed=good)
        out['checks'].append(row)
        if not good:
            out['failures'].append(row);save();raise ArithmeticError('numerical gate: '+name)
    def alarm(*_): raise TimeoutError('40-second stage wall budget')
    signal.signal(signal.SIGALRM,alarm);signal.alarm(40)
    try:
        assert sha(args.archive_zip)==ZIP_SHA,'archive hash'
        manifest=json.loads((args.archive_dir/'manifest.json').read_text())
        for name,info in manifest['files'].items():
            assert sha(args.archive_dir/name)==info['sha256'] and (args.archive_dir/name).stat().st_size==info['bytes'],name
        sys.path.insert(0,str(args.archive_dir.resolve()))
        import iv_b_production as old
        from validate_iv_b_production import synthetic,folds,digest
        for path in [Path(__file__),Path(vmod.__file__),args.archive_dir/'iv_b_production.py',args.archive_dir/'validate_iv_b_production.py']:
            out['source_sha256'][path.name]=sha(path)
        out['archive_sha256']=ZIP_SHA;out['archive_manifest_verified']=True
        previous=json.loads((args.archive_dir/'production.json').read_text())
        X,d,c,ids=synthetic();fold=folds(ids)
        out['input_sha256']=digest([q.tolist() for q in [X,d,c,ids]])
        out['fold_sha256']=digest(fold.tolist())
        assert out['input_sha256']==previous['input_sha256'] and out['fold_sha256']==previous['fold_sha256'],'fixture hashes'
        save()
        if args.stage=='numerics':
            for n in [1,7]:
                for pattern in [0,1]:
                    cc=[0]*n if pattern==0 else [0,190,10,170,90,30,150][:n]
                    mm=[13.]*n if pattern==0 else [8. if i%2==0 else -8. for i in range(n)]
                    for s in [.02,4.]:
                        for v in [0.,1e-16,1e-12,1e-8,.01,4.]:
                            q=vmod.joint(cc,mm,s,v);fine=vmod.joint(cc,mm,s,v,1e-12)
                            r,rg=reference(cc,mm,s,v);r2,rg2=reference(cc,mm,s,v,.03125)
                            row=dict(n=n,pattern=pattern,s=s,v=v,logp=q.logp,reference=r,reference_coarse=r2,gradient=q.gradient.tolist(),reference_gradient=rg.tolist(),evaluations=q.evaluations,tail_mass=q.tail_mass,tail_gradient=q.tail_gradient)
                            out['rows'].append(row);where=len(out['rows'])-1
                            check('log_reference',abs(q.logp-r),1e-7,where)
                            check('reference_refinement',abs(r-r2),1e-7,where)
                            check('candidate_refinement',abs(q.logp-fine.logp),1e-7,where)
                            for j in range(len(rg)):
                                check('score_reference',abs(q.gradient[j]-rg[j])/(1+abs(rg[j])),2e-6,[where,j])
                                check('score_refinement',abs(rg2[j]-rg[j])/(1+abs(rg[j])),2e-6,[where,j])
                            if v>=.01:
                                legacy=old.joint(cc,mm,s,math.sqrt(v),1e-12)
                                check('tau_chain',abs(q.gradient[-1]-legacy.gradient[-1]/(2*math.sqrt(v)))/(1+abs(q.gradient[-1])),2e-6,where)
                            save()
            for invalid in [-1.,float('nan'),4.1]:
                try:vmod.joint([90],[.9],.4,invalid)
                except ValueError:check('invalid_variance_rejected',0.,0.,str(invalid))
                else:check('invalid_variance_rejected',1.,0.,str(invalid))
            try:vmod.joint([90],[.9],.4,.1,max_evaluations=1)
            except ArithmeticError:check('budget_failure_rejected',0.,0.)
            else:check('budget_failure_rejected',1.,0.)
        elif args.stage=='objective':
            for kind in ['H','L']:
                for vv in [0.,1e-14,.16]:
                    t=np.array([.3,.2,-.1,np.log(.4),1.2,np.log(.2),vv])
                    for weight in ['participant','task','likelihood']:
                        val,g=vmod.objective(t,X,d,c,ids,kind,weight,1e-12);num=[]
                        for j in range(len(t)):
                            h=1e-6 if j==len(t)-1 else 1e-5;e=np.zeros_like(t);e[j]=h
                            fun=lambda z:vmod.objective(z,X,d,c,ids,kind,weight,1e-12)[0]
                            fd=(-3*val+4*fun(t+e)-fun(t+2*e))/(2*h) if j==len(t)-1 and vv<h else (fun(t+e)-fun(t-e))/(2*h)
                            num.append(fd)
                            check('full_objective_FD',abs(g[j]-fd)/(1+abs(fd)),2e-6,[kind,vv,weight,j])
                        tt=t.copy();tt[-1]=math.sqrt(vv);oval,og=old.objective(tt,X,d,c,ids,kind,weight,1e-12)
                        check('same_model_objective',abs(val-oval),1e-7,[kind,vv,weight])
                        check('complete_tau_chain',abs(og[-1]-2*math.sqrt(vv)*g[-1])/(1+abs(og[-1])),2e-6,[kind,vv,weight])
                        rv,rg=ref_objective(t,X,d,c,ids,kind,weight)
                        check('full_objective_reference',abs(val-rv),1e-7,[kind,vv,weight])
                        check('full_gradient_reference',np.max(abs(g-rg)/(1+abs(rg))),2e-6,[kind,vv,weight])
                        out['rows'].append(dict(kind=kind,v=vv,weighting=weight,objective=val,reference=rv,gradient=g.tolist(),fd=num));save()
            out['controls']=[]
            for cc,s,sign in [(np.r_[np.zeros(7,int),np.full(7,190)],4.,-1),(np.full(14,90),.02,1)]:
                xx=np.ones((14,1));dd=np.tile(np.array([1,2,5,10,20,50,100])/100,2);ii=np.repeat([0,1],7)
                t=np.array([.9,np.log(s),0.,np.log(.2),0.]);vv,gg=vmod.objective(t,xx,dd,cc,ii,'H')
                check('strict_control_sign',0. if sign*gg[-1]>0 else 1.,0.,sign)
                out['controls'].append(dict(sign=sign,variance_gradient=float(gg[-1]),objective=vv))
            B=vmod.BOUNDARY_TAU;box=vmod.bounds(1)
            for vv,want in [(0.,True),(.25*B*B,True),(B**2,True),(4*B*B,False)]:
                check('lower_band',int(vmod.boundary_band(vv)[0]!=want),0.,vv)
                for sg in [-1.,1.]:
                    t=np.array([.9,np.log(.4),1.,np.log(.2),vv]);g=np.zeros(5);g[-1]=sg
                    check('lower_projection',abs(vmod.projected_gradient(t,g,box)-(0. if want and sg>0 else 1.)),0.,[vv,sg])
            for vv,want in [((2-B)**2,True),((2-B/2)**2,True),((2-2*B)**2,False),(4.,True)]:
                check('upper_band',int(vmod.boundary_band(vv)[1]!=want),0.,vv)
                for sg in [-1.,1.]:
                    t=np.array([.9,np.log(.4),1.,np.log(.2),vv]);g=np.zeros(5);g[-1]=sg
                    check('upper_projection',abs(vmod.projected_gradient(t,g,box)-(0. if want and sg<0 else 1.)),0.,[vv,sg])
        else:
            kind,k=args.stage[0],int(args.stage[1:]);ix=fold!=k
            data=[a[ix] for a in [X,d,c,ids]]
            prior=next(q for q in previous['fits'] if q['kind']==kind and q['fold']==k)
            archived=np.array(prior['starts'][prior['selected']]['parameters'])
            starts=[archived,np.array([.8,0.,0.,np.log(.5),1.,np.log(.2),.4]),np.array([.8,0.,0.,np.log(.5),1.,np.log(.8),.8])]
            out['archived_selected']=prior['starts'][prior['selected']];out['archived_starts']=prior['starts']
            out['training_sha256']=digest([a.tolist() for a in data]);out['fold']=k;out['kind']=kind
            for start_id,physical in enumerate(starts):
                for coordinate in ['tau','variance']:
                    module=old if coordinate=='tau' else vmod;t0=physical.copy()
                    if coordinate=='variance':t0[-1]=physical[-1]**2
                    row=dict(start_id=start_id,coordinate=coordinate,initial=t0.tolist(),status='RUNNING',calls=0)
                    out['rows'].append(row);out['new_starts']+=1;save()
                    def fun(t):
                        row['calls']+=1
                        if row['calls']>1000:raise ArithmeticError('1000-call cap')
                        return module.objective(t,*data,kind)
                    try:
                        q=minimize(fun,t0,jac=True,method='L-BFGS-B',bounds=module.bounds(3),options=dict(maxiter=300,maxfun=1000,maxls=40,ftol=1e-12,gtol=1e-7))
                    except (ArithmeticError,ValueError) as e:
                        row.update(status='OPTIMIZER_ERROR',exception=repr(e),qualified=False);save();continue
                    t=q.x.copy();tv=t.copy();tt=t.copy()
                    if coordinate=='tau':tv[-1]=t[-1]**2
                    else:tt[-1]=math.sqrt(t[-1])
                    val,gv=vmod.objective(tv,*data,kind, tol=1e-12);oval,gt=old.objective(tt,*data,kind,tol=1e-12)
                    pg_tau=old.projected_gradient(tt,gt,old.bounds(3));pg_v=vmod.projected_gradient(tv,gv,vmod.bounds(3))
                    row.update(status='COMPLETED',success=bool(q.success),message=str(q.message),iterations=int(q.nit),parameters=t.tolist(),physical_tau=float(tt[-1]),objective=val,variance_gradient=gv.tolist(),tau_gradient=gt.tolist(),pg_tau=pg_tau,pg_variance=pg_v,boundaries=[j for j,(lo,hi) in enumerate(module.bounds(3)) if min(t[j]-lo,hi-t[j])<1e-5])
                    check('fitted_same_objective',abs(val-oval),1e-7,[start_id,coordinate])
                    refs=[ref_objective(tv,*data,kind,step=h)[0] for h in [.03125,.015625]]
                    row['reference_objectives']=refs
                    check('fitted_reference',abs(val-refs[1]),1e-7,[start_id,coordinate])
                    check('fitted_refinement',abs(refs[0]-refs[1]),1e-7,[start_id,coordinate])
                    screen='NOT_NEAR_ZERO'
                    if vmod.boundary_band(tv[-1])[0]:
                        zero=tv.copy();zero[-1]=0.;zval,zgrad=vmod.objective(zero,*data,kind,tol=1e-12)
                        row['zero_variance_gradient']=float(zgrad[-1]);row['slice']=[]
                        for tau in GRID:
                            point=tv.copy();point[-1]=tau*tau;loss=vmod.objective(point,*data,kind,tol=1e-12)[0]
                            row['slice'].append(dict(tau=tau,objective=loss,delta=loss-val))
                        best=min(row['slice'],key=lambda a:a['objective']);descent=False
                        if best['delta'] < -1e-7:
                            point=tv.copy();point[-1]=best['tau']**2
                            br=[ref_objective(point,*data,kind,step=h)[0] for h in [.03125,.015625]]
                            row['best_slice_reference']=br
                            check('slice_reference',abs(br[1]-best['objective']),1e-7,[start_id,coordinate])
                            check('slice_refinement',abs(br[1]-br[0]),1e-7,[start_id,coordinate])
                            descent=br[1] < refs[1]-1e-7
                        screen='BOUNDARY_DESCENT_DETECTED' if zgrad[-1]<-5e-6 or descent else 'BOUNDARY_INCONCLUSIVE' if abs(zgrad[-1])<=5e-6 else 'DIRECTION_SCREEN_PASSED'
                    row['boundary_screen']=screen
                    finite=bool(np.isfinite(val) and np.isfinite(t).all() and np.isfinite(gv).all() and np.isfinite(gt).all())
                    row['legacy_qualified']=bool(q.success and finite and pg_tau<1e-4)
                    row['qualified']=bool(row['legacy_qualified'] and pg_v<1e-4 and screen not in ['BOUNDARY_DESCENT_DETECTED','BOUNDARY_INCONCLUSIVE'])
                    print('FIT',kind,k,start_id,coordinate,val,tt[-1],pg_tau,pg_v,screen,row['qualified'],flush=True);save()
            out['selected']={coord:min([i for i,r in enumerate(out['rows']) if r['coordinate']==coord and r.get('qualified')],key=lambda i:out['rows'][i]['objective'],default=None) for coord in ['tau','variance']}
        out['status']='COMPLETED'
    except BaseException as e:
        out['status']='TIMED_OUT' if isinstance(e,TimeoutError) else 'FAILED';out['exception']=repr(e)
        print(out['status'],repr(e),flush=True)
    finally:
        signal.alarm(0);out['ended_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();save()
    print('STATUS',out['status'],'seconds',out['elapsed_seconds'],'starts',out['new_starts'],'checks',len(out['checks']),'failures',len(out['failures']),flush=True)
    return 0 if out['status']=='COMPLETED' and not out['failures'] else 1
if __name__=='__main__':sys.exit(main())
