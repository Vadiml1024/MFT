function audit(){
let max=0, checks=0, rows=[];
const assert=(x)=>{checks++;if(!x)throw Error("check "+checks)};
for(const n of [3,5,9]) for(const gamma of [.2,.4,1]) for(const nu of [.5,1,2]){
// uniform eigenmode, two equal sources, exact complex response
const a=.5-nu*nu,b=2*gamma*nu,den=a*a+b*b;
const h=[a/den,-b/den];
for(const phi of [0,Math.PI/2,Math.PI]){
const q=[Math.cos(phi),Math.sin(phi)];
const z=[h[0]+h[0]*q[0]-h[1]*q[1],h[1]+h[0]*q[1]+h[1]*q[0]];
const actual=n*(z[0]**2+z[1]**2)/2, expected=n*(1+Math.cos(phi))/den;
max=Math.max(max,Math.abs(actual-expected));assert(Math.abs(actual-expected)<1e-10);
}
}
// full path graph RK4, independent forcing runs
const n=5, g=.4, w=.5, dt=.005, steps=4000;
function run(mode,h=dt){
let y=Array(2*n).fill(0);
const f=(t,x)=>{let v=x.slice(n);return v.concat(v.map((vi,i)=>-2*g*vi-w*x[i]-(i>0?x[i]-x[i-1]:0)-(i<n-1?x[i]-x[i+1]:0)+(mode&1&&i===0?Math.cos(t):0)+(mode&2&&i===n-1?Math.cos(t+Math.PI/2):0)))};
for(let k=0;k<Math.round(20/h);k++){let t=k*h,a=f(t,y),b=f(t+h/2,y.map((v,i)=>v+h*a[i]/2)),c=f(t+h/2,y.map((v,i)=>v+h*b[i]/2)),d=f(t+h,y.map((v,i)=>v+h*c[i]));y=y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6)}
return y}
let A=run(1),B=run(2),C=run(3),fine=run(3,dt/2);
let superposition=Math.max(...C.map((v,i)=>Math.abs(v-A[i]-B[i]))), convergence=Math.max(...C.map((v,i)=>Math.abs(v-fine[i])));
assert(superposition<1e-10);assert(convergence<1e-7);
// two phase oscillators: delta'= mismatch - 2 coupling sin(delta)
for(const mismatch of [.2,1,2.2]){let delta=0, coupling=1;for(let k=0;k<20000;k++)delta+=.005*(mismatch-2*coupling*Math.sin(delta));let residual=mismatch-2*Math.sin(delta);if(mismatch<2)assert(Math.abs(residual)<1e-8);else assert(delta>20);rows.push({mismatch,delta,residual})}
// equal total effort, distinct allocation: deficits 0 vs 1
const deficit=x=>x.reduce((s,v)=>s+Math.max(0,1-v),0);assert(deficit([1,1])===0);assert(deficit([2,0])===1);
return {checks,maxUniformPowerError:max,superposition,convergence,phase:rows,seed:null};
}
console.log(JSON.stringify(audit(),null,2));