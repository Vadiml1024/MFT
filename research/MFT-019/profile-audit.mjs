function audit(){
 const G=[0,1,2,3,4], cancellation={};
 for(const [name,v] of Object.entries({additive:(x,y)=>x+y,multiplicative:(x,y)=>x+y+2*x*y,monotoneInteraction:(x,y)=>x+y+2*x*x*y,contextReversal:(x,y)=>x+y-x*y})){
 let single=0,weakPremises=0,weakFailures=0,strictPremises=0,strictFailures=0,witness=null;
 for(const a of G)for(const b of G)for(const x of G)for(const y of G){if(v(a,x)>=v(b,x)&&v(a,y)<v(b,y))single++;if(v(x,a)>=v(x,b)&&v(y,a)<v(y,b))single++;}
 for(const a of G)for(const b of G)for(const c of G)for(const x of G)for(const y of G)for(const z of G){const p=v(a,y)-v(b,x),q=v(b,z)-v(c,y),s=v(a,z)-v(c,x);if(p>=0&&q>=0){weakPremises++;if(s<0){weakFailures++;witness??={a,b,c,x,y,z,p,q,s};}}if(p>0&&q>0){strictPremises++;if(s<=0)strictFailures++;}}
 cancellation[name]={single,weakPremises,weakFailures,strictPremises,strictFailures,witness};
 }
 if(cancellation.additive.weakFailures||cancellation.additive.single||cancellation.multiplicative.weakFailures||!cancellation.monotoneInteraction.weakFailures)throw Error("cancellation");
 const radial=(x,y)=>1/(1+(x*x+y*y)/2/.16),asym=(x,y)=>1/(1+(.8*x*x+.2*y*y)/.16);
 const gen={radial,asym,profile:(x,y)=>.9-.5*x-.15*y,interaction:(x,y)=>.9-.4*x-.15*y-.25*x*y};
 const features={radial:(x,y)=>[1,radial(x,y)],asym:(x,y)=>[1,asym(x,y)],profile:(x,y)=>[1,x,y],interaction:(x,y)=>[1,x,y,x*y]};
 const points=[];for(let i=0;i<=10;i++)for(let j=0;j<=10;j++)points.push({i,j,x:i/10,y:j/10});
 const train=points.filter(p=>(p.i+2*p.j)%4!==0),test=points.filter(p=>(p.i+2*p.j)%4===0);
 function fit(rows,k){let a=Array.from({length:k},(_,i)=>Array.from({length:k+1},(_,j)=>rows.reduce((s,r)=>s+r.f[i]*(j===k?r.y:r.f[j]),0)));for(let i=0;i<k;i++){let p=i;for(let j=i+1;j<k;j++)if(Math.abs(a[j][i])>Math.abs(a[p][i]))p=j;[a[i],a[p]]=[a[p],a[i]];let d=a[i][i];if(Math.abs(d)<1e-10)throw Error("singular");a[i]=a[i].map(t=>t/d);for(let j=0;j<k;j++)if(j!==i){let v=a[j][i];a[j]=a[j].map((t,l)=>t-v*a[i][l]);}}return a.map(r=>r[k]);}
 let seed=1903;const random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const runs=[];
 for(const [g,f] of Object.entries(gen))for(const noise of [0,.05])for(let rep=0;rep<(noise?30:1);rep++){const ys=new Map(points.map(p=>[p,f(p.x,p.y)+noise*(2*random()-1)]));const fits={};for(const [m,h] of Object.entries(features)){const beta=fit(train.map(p=>({f:h(p.x,p.y),y:ys.get(p)})),h(0,0).length);const rmse=Math.sqrt(test.reduce((s,p)=>s+(h(p.x,p.y).reduce((a,v,i)=>a+v*beta[i],0)-ys.get(p))**2,0)/test.length);if(!Number.isFinite(rmse))throw Error("nonfinite");fits[m]={beta,rmse};}if(!noise&&fits[g].rmse>1e-10)throw Error("generator recovery");runs.push({g,noise,rep,fits});}
 const means={};for(const g of Object.keys(gen))for(const noise of [0,.05]){const rows=runs.filter(r=>r.g===g&&r.noise===noise);means[g+"_"+noise]=Object.fromEntries(Object.keys(features).map(m=>[m,rows.reduce((s,r)=>s+r.fits[m].rmse,0)/rows.length]));}
 return {seed:1903,grid:5,cancellation,train:train.length,test:test.length,datasets:runs.length,fits:runs.length*4,means,runs,empirical_observations:0};
}
console.log(JSON.stringify(audit(),null,2));
