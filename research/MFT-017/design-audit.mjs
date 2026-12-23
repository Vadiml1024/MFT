// Synthetic design sensitivity, not human data or a recruitment power calculation.
// Equal opportunity, known independent distance, known generator probabilities.
// Fit candidate radius on training distances by expected Bernoulli log loss;
// evaluate distinct held-out distances. No random draws or participant data.
const kernels={flat:(x)=>1,H:x=>1/(1+x),L:x=>1/(1+x*x),E:x=>Math.exp(-Math.LN2*x),G:x=>Math.exp(-Math.LN2*x*x)};
const train=[.05,.15,.3,.5,.75,.95],test=[.1,.22,.4,.65,.85];
const costs=[.1,.3,.5,.7,.9,1.1];
const rs=Array.from({length:151},(_,i)=>.05+i*.01);
const prob=(k,d,c,r)=>1/(1+Math.exp(-(kernels[k](d/r)-c)/.2));
const loss=(p,q)=>-p*Math.log(q)-(1-p)*Math.log1p(-q);
function risk(gen,gr,fit,fr,ds,transform=x=>x){
 let sum=0,n=0;for(const d of ds)for(const c of costs){sum+=loss(prob(gen,d,c,gr),prob(fit,transform(d),c,fr));n++}return sum/n;
}
const rows=[];for(const gen of Object.keys(kernels))for(const gr of [.15,.35,.75]){
 const fits=Object.keys(kernels).map(fit=>{let best=Infinity,fr=0;for(const r of rs){const z=risk(gen,gr,fit,r,train);if(z<best){best=z;fr=r}}return {fit,r:fr,loss:risk(gen,gr,fit,fr,test)}});
 const base=risk(gen,gr,gen,gr,test);rows.push({gen,gr,oracle:base,fits:fits.map(f=>({...f,excess:f.loss-base}))});
}
let equivalenceError=0;for(const d of [...train,...test])for(const c of costs)for(const r of [.15,.35,.75])equivalenceError=Math.max(equivalenceError,Math.abs(prob("L",d,c,r)-prob("H",d*d,c,r*r)));
const result={rows,comparisons:rows.length*5,trainDistances:train,testDistances:test,costs,radiusGrid:[.05,1.55,.01],equivalenceError};
console.log(JSON.stringify(result,null,2));
