// Run: node audit.mjs; deterministic exhaustive synthetic fixtures.
let checks=0; const assert=x=>{if(!x)throw Error("failed check "+checks);checks++};
const max=(a,f)=>a.filter(x=>a.every(y=>f(x)>=f(y)));
const ids=a=>a.map(x=>x.id).sort().join(",");
let cases=0,disagree=0,fieldBlocked=0,empty=0,nearWinFarLoss=0;
for(let n=0;n<=8;n++)for(let f=0;f<=8;f++)for(let d=1;d<=6;d++)for(let floor=0;floor<=2;floor++){
 const A=[{id:"near",n,f:0,ok:true},{id:"far",n:0,f,ok:true},{id:"coerce",n:9,f:9,ok:false}];
 // Common comparable benefit units only; coercive alternative is explicitly stipulated blocked.
 const U=max(A,x=>x.n+x.f), safe=A.filter(x=>x.ok), eligible=safe.filter(x=>x.f>=floor);
 const F=max(eligible,x=>x.n+x.f/(1+d*d)), W=max(eligible,x=>(1+d*d)*x.n+x.f);
 const E=max(safe,x=>x.n+x.f);
 const P=max(safe,x=>Math.min(x.n,x.f)); // deliberately narrow maximin proxy
 const R=F.filter(x=>E.includes(x)&&P.includes(x));
 cases++; if(ids(F)!==ids(E))disagree++;if(!F.length)empty++;
 if(U.some(x=>!x.ok))fieldBlocked++; // counts unrestricted welfare, not MFT
 if(F.some(x=>x.id==="near")&&E.every(x=>x.id==="far")&&f>0)nearWinFarLoss++;
 assert(ids(F)===ids(W));assert(F.every(x=>x.ok&&x.f>=floor));assert(R.every(x=>F.includes(x)&&E.includes(x)&&P.includes(x)));
 assert(ids(F)===ids(max([...eligible].reverse(),x=>x.n+x.f/(1+d*d))));
 assert(ids(R)===ids(R.filter(x=>F.includes(x))));assert(Boolean(F.length)===Boolean(eligible.length));
}
console.log(JSON.stringify({cases,disagree,unrestrictedWelfareSelectsBlocked:fieldBlocked,empty,nearWinFarLoss,checks},null,2));