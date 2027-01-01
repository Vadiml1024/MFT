"""Bounded reproducible SYNTHETIC validation; never acquires participant data."""
from __future__ import annotations
import argparse, hashlib, json, os, platform, sys, time
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import minimize_scalar
from scipy.special import expit
import iv_b_production as p

BASE='3d614e78bc0246d014e1a237b27ba35179ad76f3'
SEED=20270101

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def folds(ids):
    keys=[('int',str(int(i))) for i in ids]
    ordered=sorted(set(keys),key=lambda x:(hashlib.sha256(f'2020:{x[0]}:{x[1]}'.encode()).digest(),x))
    assignment={key:n%5 for n,key in enumerate(ordered)}
    return np.array([assignment[key] for key in keys])

def synthetic():
    rng=np.random.Generator(np.random.PCG64(SEED))
    X,d,c,ids=[],[],[],[]
    for i in range(10):
        n=1+i%7; b=.4*rng.normal()
        for rank in [1,2,5,10,20,50,100][:n]:
            x=[1.,float(i%2),float((i//2)%2)]; distance=rank/100
            mu=-.15+.2*x[1]-.1*x[2]+1.5/(1+distance/.2)
            value=mu+b+.25*rng.logistic()
            category=int(p.CATEGORIES[np.searchsorted(np.arange(0,1.81,.2),value,side='right')])
            X.append(x);d.append(distance);c.append(category);ids.append(i)
    return np.array(X),np.array(d),np.array(c),np.array(ids)


def reference(c,mu,s,tau,step=.015625):
    """Different mode search/algebra and composite 8-point Gauss-Legendre rule."""
    c,mu=np.array(c),np.array(mu); y=np.searchsorted(p.CATEGORIES,c)
    def parts(z):
        z=np.atleast_1d(z);m=mu[None,:]+tau*z[:,None]
        a=((y-1)*.2-m)/s;b=(y*.2-m)/s;g=.2/s
        lp=a+np.log(np.expm1(g))-np.logaddexp(0,a)-np.logaddexp(0,b)
        dm=(expit(a)+expit(b)-1)/s
        ds=a*expit(a)-b*expit(-b)-g/np.expm1(g)
        lo,hi=y==0,y==10
        lp[:,lo]=-np.logaddexp(0,-b[:,lo]);dm[:,lo]=-expit(-b[:,lo])/s;ds[:,lo]=-b[:,lo]*expit(-b[:,lo])
        lp[:,hi]=-np.logaddexp(0,a[:,hi]);dm[:,hi]=expit(a[:,hi])/s;ds[:,hi]=a[:,hi]*expit(a[:,hi])
        return lp.sum(axis=1)-z*z/2-p.LOG_NORMAL,np.column_stack((dm,ds.sum(axis=1),z*dm.sum(axis=1)))
    bound=len(c)*abs(tau)/s+1
    opt=minimize_scalar(lambda z:-parts([z])[0][0],bounds=(-bound,bound),method='bounded',options={'xatol':1e-12,'maxiter':300})
    if not opt.success: raise ArithmeticError('reference mode search failed')
    mode=float(opt.x);peak=parts([mode])[0][0]
    nodes=np.array([-.9602898564975363,-.7966664774136267,-.5255324099163290,-.1834346424956498,.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363])
    weights=np.array([.1012285362903763,.2223810344533745,.3137066458778873,.3626837833783620,.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763])
    n=int(np.ceil(24/step));half=12/n
    z=(mode-12+(np.arange(n)+.5)*24/n)[:,None]+half*nodes
    lf,sc=parts(z.ravel());w=np.tile(weights*half,n)*np.exp(lf-peak)
    return float(peak+np.log(w.sum())),(w@sc)/w.sum()


def fd(fun,t):
    out=[]
    for j in range(len(t)):
        h=1e-5*max(1,abs(t[j])); e=np.zeros_like(t);e[j]=h
        out.append((-fun(t+2*e)+8*fun(t+e)-8*fun(t-e)+fun(t-2*e))/(12*h))
    return np.array(out)

class Record:
    def __init__(self):self.tests={};self.failures=[];self.rows=[]
    def check(self,name,error,limit,context=None):
        error=float(error)
        item=self.tests.setdefault(name,{'checks':0,'max':0.,'limit':limit,'failures':0})
        item['checks']+=1
        if np.isfinite(error):item['max']=max(item['max'],error)
        if not np.isfinite(error) or error>limit:
            item['failures']+=1;self.failures.append({'test':name,'value':error if np.isfinite(error) else str(error),'context':context})
    def exception(self,where,e): self.failures.append({'test':'exception','context':where,'message':str(e)})


def checks(out,save):
    r=Record();X,d,c,ids=synthetic();cases=[]
    for n in range(1,8):
        for pat in range(4):
            cc=[0]*n if pat==0 else [190]*n if pat==1 else [0,190,10,170,90,30,150][:n] if pat==2 else [10,30,50,70,90,110,130][:n]
            mu=[13-i if pat==0 else -13+i if pat==1 else (8 if i%2==0 else -8) if pat==2 else 1.8-i*.3 for i in range(n)]
            for s in [.02,.1,4.]:
                for tau in [0.,.1,1.,2.]:cases.append((cc,mu,s,tau))
    for n in [1,7]:
        for pattern in range(3):
            cc=([0]*n if pattern==0 else [190]*n if pattern==1 else [0,190,10,170,90,30,150][:n])
            mu=([-13]*n if pattern==0 else [19]*n if pattern==1 else [-13,19,-13,19,-13,19,-13][:n])
            for s in [.02,4.]:
                for tau in [1e-8,1e-4,.01,2.]:cases.append((cc,mu,s,tau))
    oldfile=Path(__file__).parent/'results/iv-b-joint-ci.json'
    old=json.loads(oldfile.read_text())['rows'] if oldfile.exists() else None
    for number,(cc,mu,s,tau) in enumerate(cases):
        try:
            a=p.joint(cc,mu,s,tau);b=p.joint(cc,mu,s,tau,1e-12)
            ref,rg=reference(cc,mu,s,tau);ref2,_=reference(cc,mu,s,tau,.03125)
            r.check('joint_reference',abs(a.logp-ref),1e-7,number)
            r.check('reference_refinement',abs(ref-ref2),1e-7,number)
            r.check('candidate_refinement',abs(a.logp-b.logp),1e-7,number)
            for j in range(len(rg)):r.check('posterior_gradient_reference',abs(a.gradient[j]-rg[j])/(1+abs(rg[j])),2e-6,[number,j])
            r.check('tail_mass',a.tail_mass,1e-12,number);r.check('tail_gradient',a.tail_gradient,1e-10,number)
            if old is not None and number<336:
                r.check('PR49_archive',abs(a.logp-old[number]['reference']),1e-7,number)
            r.rows.append(dict(case=number,logp=a.logp,reference=ref,gradient=a.gradient.tolist(),reference_gradient=rg.tolist(),evaluations=a.evaluations,tail_mass=a.tail_mass,tail_gradient=a.tail_gradient))
        except Exception as e:r.exception(number,e)
        if (number+1)%24==0:
            out.update(tests=r.tests,failures=r.failures,rows=r.rows,completed_cases=number+1)
            save();print('CHECKPOINT',number+1,flush=True)
    parameters=[np.array([.2,.1,-.15,np.log(.4),1.2,np.log(.2),.5]),
                np.array([-.5,.2,.1,np.log(4.),0.,np.log(10.),0.]),
                np.array([5.,4.,4.,np.log(.02),6.,np.log(.001),2.])]
    objective_rows=[]
    for kind in ['H','L']:
        for num,t in enumerate(parameters):
            for weight in ['participant','task','likelihood']:
                value,g=p.objective(t,X,d,c,ids,kind,weight)
                numerical=fd(lambda z:p.objective(z,X,d,c,ids,kind,weight,tol=1e-12)[0],t)
                for j in range(len(t)):r.check('objective_gradient',abs(g[j]-numerical[j])/(1+abs(numerical[j])),2e-6,[kind,num,weight,j])
                mu,J=p.mean_jacobian(t,X,d,kind);manual=0.;mg=np.zeros(len(t))
                for ident in np.unique(ids):
                    ix=np.flatnonzero(ids==ident);lp,sc=reference(c[ix],mu[ix],np.exp(t[3]),t[-1])
                    w=1/(10*len(ix)) if weight=='participant' else 1/len(c) if weight=='task' else 1.
                    manual-=w*lp; v=J[ix].T@sc[:-2];v[3]+=sc[-2];v[-1]+=sc[-1];mg-=w*v
                manual+=.005*np.sum(t[1:3]**2);mg[1:3]+=.01*t[1:3]
                r.check('full_objective_reference',abs(value-manual),1e-7,[kind,num,weight])
                r.check('full_gradient_reference',np.max(np.abs(g-mg)/(1+np.abs(mg))),2e-6,[kind,num,weight])
                objective_rows.append(dict(kind=kind,parameter_case=num,weighting=weight,objective=value,reference=manual,gradient=g.tolist(),fd=numerical.tolist()))
            zero=t.copy();zero[-1]=0.;value,g=p.objective(zero,X,d,c,ids,kind)
            mu,J=p.mean_jacobian(zero,X,d,kind);lp,dm,ds=p.observations(c,mu,np.exp(zero[3]),[0.],0.)
            weights=np.array([1/(10*np.sum(ids==i)) for i in ids]);manual=-weights@lp[0]+.005*np.sum(zero[1:3]**2)
            r.check('zero_tau_objective',abs(value-manual),1e-10,[kind,num]);r.check('zero_tau_gradient',abs(g[-1]),1e-12,[kind,num])
    t=parameters[0];perm=np.arange(len(c))[::-1]
    for kind in ['H','L']:
        val,g=p.objective(t,X,d,c,ids,kind)
        rev,gg=p.objective(t,X[perm],d[perm],c[perm],ids[perm],kind)
        r.check('objective_permutation',abs(val-rev),1e-9,kind);r.check('gradient_permutation',np.max(abs(g-gg)),1e-8,kind)
        duplicate=p.objective(t,np.tile(X,(2,1)),np.tile(d,2),np.tile(c,2),np.r_[ids,ids+10],kind)[0]
        r.check('duplicate_participant_weighting',abs(val-duplicate),1e-9,kind)
        score=p.scores(t,X,d,c,ids,kind)
        logs=p.predict(t,X,d,kind);perloss=-logs[np.arange(len(c)),np.searchsorted(p.CATEGORIES,c)]
        r.check('marginal_PB_score',abs(score['marginal_participant']-np.mean([perloss[ids==i].mean() for i in range(10)])),1e-10,kind)
        r.check('marginal_TW_score',abs(score['marginal_task']-perloss.mean()),1e-10,kind)
        r.check('joint_PB_score',abs(score['joint_participant']-(val-.005*np.sum(t[1:3]**2))),1e-10,kind)
        r.check('joint_TW_score',abs(score['joint_task']-(p.objective(t,X,d,c,ids,kind,'task')[0]-.005*np.sum(t[1:3]**2))),1e-10,kind)
        r.check('label_free_prediction',np.max(abs(logs-p.predict(t,X,d,kind))),0.,kind)
        r.check('singleton_scores',abs((p.objective(t,X,d,c,np.arange(len(c)),kind)[0]-.005*np.sum(t[1:3]**2))-perloss.mean()),1e-9,kind)
    f=folds(ids)
    for k in range(5):
        r.check('fold_disjointness',len(set(ids[f==k])&set(ids[f!=k])),0.,k)
        r.check('fold_nonempty',int(not np.any(f==k) or not np.any(f!=k)),0.,k)
    r.check('fold_permutation',np.max(abs(f[perm]-folds(ids[perm]))),0.)
    try:
        from observation_model import participant_folds
        r.check('inherited_fold_equality',np.max(abs(f-np.array(participant_folds(ids.tolist(),k=5,seed=2020)))),0.)
        inherited='PASS'
    except ImportError:inherited='NOT RUN: source module unavailable in local sandbox; required in CI'
    rejected=0
    for args in [([],[],1.,1.),([1],[0.],1.,1.),([0],[np.nan],1.,1.),([0],[0.],0.,1.),([0],[0.],1.,3.)]:
        try:p.joint(*args)
        except ValueError:rejected+=1
    r.check('invalid_rejection',5-rejected,0.)
    try:p.joint([0,190],[-13.,19.],.02,2.,max_evaluations=1);r.check('budget_rejection',1,0.)
    except ArithmeticError:r.check('budget_rejection',0,0.)
    out.update(tests=r.tests,failures=r.failures,rows=r.rows,objective_rows=objective_rows,
               archive_comparison='PASS/FAIL in tests' if old is not None else 'NOT RUN locally; required in CI',inherited_fold=inherited)


def fitting(out,save):
    X,d,c,ids=synthetic();f=folds(ids);runs=[];failures=[];refinements=[]
    for kind in ['H','L']:
        for k in range(5):
            tr=f!=k;te=~tr;data=[a[tr] for a in [X,d,c,ids]]
            row=dict(kind=kind,fold=k,train_hash=digest([a.tolist() for a in data]),test_hash=digest([a[te].tolist() for a in [X,d,c,ids]]),train_participants=len(np.unique(ids[tr])),test_participants=len(np.unique(ids[te])),starts=[])
            for radius,tau in zip([.05,.2,.8],[.1,.4,.8]):
                begin=time.perf_counter();q=p.fit_start(*data,kind,radius,tau);q['seconds']=time.perf_counter()-begin;row['starts'].append(q)
                print('START',kind,k,radius,q['qualified'],q.get('projected_gradient'),q['calls'],flush=True)
            ok=[q for q in row['starts'] if q['qualified']]
            if not ok:
                failures.append(dict(kind=kind,fold=k,error='no qualifying start'));row['selected']=None
            else:
                selected=min(ok,key=lambda q:q['objective']);t=np.array(selected['parameters']);row['selected']=row['starts'].index(selected)
                value,g=p.objective(t,*data,kind,tol=1e-12)
                low,lg=p.objective(t,*data,kind)
                score=p.scores(t,X[te],d[te],c[te],ids[te],kind)
                tight=p.scores(t,X[te],d[te],c[te],ids[te],kind,tol=1e-12)
                refinement=dict(kind=kind,fold=k,objective=abs(value-low),gradient=float(np.max(abs(g-lg)/(1+abs(g)))),scores=max(abs(score[name]-tight[name]) for name in score))
                refinements.append(refinement);row['test_scores']=score
                if refinement['objective']>=1e-4 or refinement['gradient']>2e-6 or refinement['scores']>=1e-4:failures.append(dict(kind=kind,fold=k,error='refinement',details=refinement))
                if p.projected_gradient(t,g,p.bounds(3))>=1e-4:failures.append(dict(kind=kind,fold=k,error='tight projected gradient'))
                if kind=='H' and k==0:
                    repeat=p.fit_start(*data,kind,.05,.1);original=row['starts'][0]
                    out['deterministic_repeat']={'qualified_equal':repeat['qualified']==original['qualified'],'objective_difference':abs(repeat.get('objective',0)-original.get('objective',0)),'parameter_difference':float(np.max(abs(np.array(repeat.get('parameters',[0]))-np.array(original.get('parameters',[0])))))}
                    if not out['deterministic_repeat']['qualified_equal'] or out['deterministic_repeat']['objective_difference']>1e-10 or out['deterministic_repeat']['parameter_difference']>1e-8:failures.append({'error':'deterministic repeat'})
                    injected=p.fit_start(*data,kind,.05,.1,maxiter=0);out['injected_failure']=injected
                    if injected['qualified']:failures.append({'error':'injected optimizer exhaustion accepted'})
            runs.append(row);out.update(fits=runs,optimizer_failures=failures,fit_refinements=refinements);save()
    out['qualified_fits']=sum(row['selected'] is not None for row in runs)
    out['failed_starts']=sum(not q['qualified'] for row in runs for q in row['starts'])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--stage',choices=['checks','fits','all'],default='all');ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    X,d,c,ids=synthetic();begin=time.perf_counter()
    out=dict(base=BASE,synthetic_only=True,empirical_fits=0,amendment_activated=False,seed=SEED,fold_seed=2020,
             versions={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__},
             source_sha256={name:hashlib.sha256((Path(__file__).parent/name).read_bytes()).hexdigest() for name in ['iv_b_production.py','validate_iv_b_production.py']},
             input_sha256=digest([a.tolist() for a in [X,d,c,ids]]),fold_sha256=digest(folds(ids).tolist()),
             synthetic_participants=10,synthetic_tasks=len(c),stage=args.stage)
    def save():
        out['elapsed_seconds']=time.perf_counter()-begin
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    try:
        if args.stage in ['checks','all']:checks(out,save);save()
        if args.stage in ['fits','all']:fitting(out,save)
    except Exception as e:out['fatal_error']=repr(e)
    save()
    summary={k:v for k,v in out.items() if k not in ('rows','objective_rows','fits')}
    print('IV_B_PRODUCTION '+json.dumps(summary,allow_nan=False),flush=True)
    if out.get('failures') or out.get('optimizer_failures') or out.get('fatal_error'):sys.exit(1)

if __name__=='__main__':main()
