function audit(){
 const alpha=.05,K=6,N=2000,ns=[8,16,32,64,128];
 let seed=1904;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 function tail(n,p,k){if(k>n)return 0;if(k<=0)return 1;if(p===0)return 0;if(p===1)return 1;let term=(1-p)**n,sum=0;for(let j=0;j<=n;j++){if(j>=k)sum+=term;term*=((n-j)/(j+1))*p/(1-p);}return sum;}
 const cases=[["null_boundary",[.95,.95,.5]],["additive_strict",[.95,.95,.1]],["weak_violation",[.65,.65,.65]],["moderate_violation",[.8,.8,.8]],["strong_violation",[.95,.95,.95]],["persistent_bias",null]];
 const rows=[];
 for(const n of ns){let k=0;while(k<=n&&tail(n,.5,k)>alpha/K)k++;if(tail(n,.5,k)>alpha/K+1e-14)throw Error("size");
 for(const [name,ps] of cases){let count=0;for(let rep=0;rep<N;rep++){let s=[0,0,0];if(ps){for(let j=0;j<3;j++)for(let i=0;i<n;i++)s[j]+=Number(rng()<ps[j]);}else{s=[n,n,rng()<.2?n:0];}count+=Number(s.every(x=>x>=k));}const exact=ps?ps.reduce((a,p)=>a*tail(n,p,k),1):(k<=n?.2:0);if(Math.abs(count/N-exact)>.065)throw Error("simulation discrepancy");rows.push({n,k,scenario:name,certified:count,replicates:N,exact,edge_null_tail:tail(n,.5,k)});}
 }
 const anchors=[.125,.25,.5,1,2,4],qvals=[.5,1,2,3],ratios=[];
 for(const q of qvals){let maxCycleError=0,maxLabelError=0;for(const a of anchors)for(const b of anchors)for(const c of anchors){const ab=(a/b)**q,bc=(b/c)**q,ac=(a/c)**q;maxCycleError=Math.max(maxCycleError,Math.abs(Math.log(ab)+Math.log(bc)-Math.log(ac)));maxLabelError=Math.max(maxLabelError,Math.abs(Math.log(ab)-Math.log(a/b)));}if(maxCycleError>1e-12)throw Error("ratio closure");ratios.push({q,maxCycleError,maxLabelError});}
 return {seed:1904,alpha,K,N,ns,rows,ratioTriples:anchors.length**3*qvals.length,ratios,replicates:rows.length*N,empirical_observations:0};
}
console.log(JSON.stringify(audit(),null,2));
