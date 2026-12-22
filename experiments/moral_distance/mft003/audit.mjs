// Deterministic MFT-003 synthetic checks. Modern Node.js, no dependencies.
function audit(){
 const r=.35,n=2,ds=[.05,.1,.2,.35,.5,.7,.9];
 const w=(d,r,n)=>1/(1+(d/r)**n);
 const profiles=[["remote_close",[.05,.1,.9]],["frequent_coworker",[.7,.5,.1]],["one_large_gap",[0,1,0]],["balanced_gaps",[.5,.5,.5]]];
 const norm=(z,a,p)=>z.reduce((s,v,i)=>s+a[i]*v**p,0)**(1/p);
 const eq=[1/3,1/3,1/3],alt=[.6,.3,.1];
 let checks=0;const ck=(c,m)=>{checks++;if(!c)throw Error(m)};
 const close=(a,b,tol=1e-12)=>Math.abs(a-b)<tol;
 const vals=ds.map(d=>({d,w:w(d,r,n),w_scaled:w(3*d,3*r,n),w_squared:w(d*d,r*r,1)}));
 for(const v of vals){ck(close(v.w,v.w_scaled),"scale");ck(close(v.w,v.w_squared),"nonlinear");}
 const [x,y]=[.1,.7],lx=Math.log(x),ly=Math.log(y),tx=Math.log(1/w(x,r,n)-1),ty=Math.log(1/w(y,r,n)-1);
 const nn=(ty-tx)/(ly-lx),rr=Math.exp(lx-tx/nn);
 ck(close(nn,n),"recover n");ck(close(rr,r),"recover r");
 const geometry=profiles.map(([id,z])=>({id,z,L1:norm(z,eq,1),L2:norm(z,eq,2),weightedL2:norm(z,alt,2)}));
 ck(geometry[0].L2>geometry[1].L2&&geometry[0].weightedL2<geometry[1].weightedL2,"weight reversal");
 ck(geometry[2].L1<geometry[3].L1&&geometry[2].L2>geometry[3].L2,"norm reversal");
 ck(close(norm([1,1,1],eq,2),1)&&norm([0,0,0],eq,2)===0,"anchors");
 const designs=[[.35],[.30,.35,.40],ds].map(d=>{
  let A=0,B=0,C=0;
  for(const x of d){const v=w(x,r,n),p=1/(1+Math.exp(-(v-.5)/.2)),g0=n*v*(1-v)/.2,g1=-Math.log(x/r)*v*(1-v)/.2;A+=p*(1-p)*g0*g0;B+=p*(1-p)*g0*g1;C+=p*(1-p)*g1*g1;}
  const determinant=A*C-B*B,conditionalPerTrial=(C-B*B/A)/d.length;
  ck(determinant>=-1e-12,"PSD");
  return {d,A,B,C,determinant,conditionalPerTrial};
 });
 ck(designs[0].determinant===0,"half point rank");
 ck(designs[2].conditionalPerTrial>designs[1].conditionalPerTrial,"spread design");
 // A full-weight vector can be represented by different feature weights on a
 // collinear design; normalized weights do not themselves identify geometry.
 for(const x of ds)ck(close(norm([x,x,x],eq,2),norm([x,x,x],alt,2)),"collinear profiles");
 return {checks,parameters:{r,n,amplitude:1,benefit:1,cost:.5,choiceNoise:.2},recovered:{n:nn,r:rr},vals,geometry,designs,scope:"Deterministic synthetic examples, no observations or estimated empirical parameters."};
}
import {writeFileSync} from "node:fs";
const result=audit();
writeFileSync(new URL("./results.json",import.meta.url),JSON.stringify(result,null,2)+"\n");
console.log(JSON.stringify(result,null,2));
