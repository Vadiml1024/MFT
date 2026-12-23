// Deterministic synthetic path graph; run with node audit.mjs
const N=5,g=.4,k=.5,c=1,D=.8,dt=.001;
const lap=x=>x.map((v,i)=>(i>0?v-x[i-1]:0)+(i<N-1?v-x[i+1]:0));
const f=z=>{const u=z.slice(0,N),v=z.slice(N),l=lap(u);return [...v,...u.map((x,i)=>-2*g*v[i]-k*x-c*c*l[i])]};
const fd=u=>lap(u).map((x,i)=>-D*x-k*u[i]);
const step=(z,h,F)=>{const a=F(z),b=F(z.map((x,i)=>x+h*a[i]/2)),q=F(z.map((x,i)=>x+h*b[i]/2)),r=F(z.map((x,i)=>x+h*q[i]));return z.map((x,i)=>x+h*(a[i]+2*b[i]+2*q[i]+r[i])/6)};
const energy=z=>{const u=z.slice(0,N),v=z.slice(N);return .5*(v.reduce((s,x)=>s+x*x,0)+k*u.reduce((s,x)=>s+x*x,0)+c*c*u.slice(1).reduce((s,x,i)=>s+(x-u[i])**2,0))};
function run(h){let z=[1,0,0,0,0,0,0,0,0,0],u=z.slice(0,N),prev=energy(z),violations=0,rows=[];for(let j=0;j<=Math.round(10/h);j++){if(j%Math.round(1/h)===0)rows.push({t:j*h,wave:z.slice(0,N),diffusion:u,energy:energy(z)});if(j===Math.round(10/h))break;z=step(z,h,f);u=step(u,h,fd);const e=energy(z);if(e>prev+1e-12)violations++;prev=e;}return {rows,violations}}
const a=run(dt),b=run(dt/2);const error=Math.max(...a.rows.flatMap((r,i)=>r.wave.map((x,j)=>Math.abs(x-b.rows[i].wave[j]))));const result={N,g,k,c,D,dt,energyViolations:a.violations,stepHalvingMaxError:error,rows:a.rows};if(a.violations||error>1e-8)throw Error("audit failed");
console.log(JSON.stringify(result,null,2));
