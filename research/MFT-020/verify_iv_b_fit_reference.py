"""Post-fit verification of SYNTHETIC output, without any further optimization."""
import argparse,json,inspect,hashlib,time
from pathlib import Path
import numpy as np
import iv_b_production as p
from validate_iv_b_production import synthetic,folds,reference,Record

def main():
    ap=argparse.ArgumentParser();ap.add_argument('input',type=Path);ap.add_argument('output',type=Path);args=ap.parse_args()
    begin=time.perf_counter();raw=args.input.read_bytes();data=json.loads(raw);X,d,c,ids=synthetic();f=folds(ids);r=Record();rows=[]
    if not data.get('synthetic_only') or data['empirical_fits']!=0 or data.get('qualified_fits')!=10:
        raise ValueError('full ten-fold synthetic result required')
    r.check('prediction_signature',int(bool({'ids','c','y','outcomes'} & set(inspect.signature(p.predict).parameters))),0.)
    for k in range(5):
        h=next(x for x in data['fits'] if x['kind']=='H' and x['fold']==k)
        l=next(x for x in data['fits'] if x['kind']=='L' and x['fold']==k)
        r.check('matched_train_test_hashes',int(h['train_hash']!=l['train_hash'] or h['test_hash']!=l['test_hash']),0.,k)
        mutant=c.copy();mutant[f==k]=p.CATEGORIES[(np.searchsorted(p.CATEGORIES,mutant[f==k])+5)%11]
        r.check('heldout_mutation_firewall',int(not np.array_equal(c[f!=k],mutant[f!=k])),0.,k)
    for fit in data['fits']:
        kind,k=fit['kind'],fit['fold'];tr=f!=k;te=~tr
        t=np.array(fit['starts'][fit['selected']]['parameters']);mu,J=p.mean_jacobian(t,X,d,kind)
        objectives=[];gradients=[];all_scores=[]
        for step in [.03125,.015625]:
            value=0.;g=np.zeros(len(t));marginal=[];joint=[];counts=[]
            for i in np.unique(ids[tr]):
                ix=np.flatnonzero(ids==i);lp,sc=reference(c[ix],mu[ix],np.exp(t[3]),t[-1],step)
                w=1/(len(np.unique(ids[tr]))*len(ix));value-=w*lp
                gg=J[ix].T@sc[:-2];gg[3]+=sc[-2];gg[-1]+=sc[-1];g-=w*gg
            value+=.005*np.sum(t[1:3]**2);g[1:3]+=.01*t[1:3]
            for i in np.unique(ids[te]):
                ix=np.flatnonzero(ids==i);joint.append(-reference(c[ix],mu[ix],np.exp(t[3]),t[-1],step)[0]);counts.append(len(ix))
                marginal.append([-reference([c[j]],[mu[j]],np.exp(t[3]),t[-1],step)[0] for j in ix])
            all_scores.append(dict(marginal_participant=float(np.mean([np.mean(v) for v in marginal])),marginal_task=float(np.mean([v for a in marginal for v in a])),joint_participant=float(np.mean(np.array(joint)/counts)),joint_task=float(np.sum(joint)/sum(counts))))
            objectives.append(value);gradients.append(g)
        v,gg=p.objective(t,X[tr],d[tr],c[tr],ids[tr],kind)
        r.check('fitted_reference_refinement',abs(objectives[0]-objectives[1]),1e-7,[kind,k])
        r.check('fitted_objective_reference',abs(v-objectives[1]),1e-7,[kind,k])
        r.check('fitted_gradient_reference',np.max(abs(gg-gradients[1])/(1+abs(gradients[1]))),2e-6,[kind,k])
        for name,value in fit['test_scores'].items():
            r.check('fitted_score_reference',abs(value-all_scores[1][name]),1e-7,[kind,k,name])
            r.check('fitted_score_reference_refinement',abs(all_scores[0][name]-all_scores[1][name]),1e-7,[kind,k,name])
        rows.append(dict(kind=kind,fold=k,reference_objective=objectives[1],reference_gradient=gradients[1].tolist(),reference_scores=all_scores[1]))
    out=dict(synthetic_only=True,empirical_fits=0,input_sha256=hashlib.sha256(raw).hexdigest(),source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),tests=r.tests,failures=r.failures,rows=rows,elapsed_seconds=time.perf_counter()-begin)
    args.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    print('IV_B_POSTFIT_REFERENCE '+json.dumps({k:v for k,v in out.items() if k!='rows'}),flush=True)
    if r.failures:raise SystemExit(1)

if __name__=='__main__':main()
