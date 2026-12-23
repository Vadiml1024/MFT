const V=Array.from({length:16},(_,i)=>Array.from({length:2},(_,t)=>Array.from({length:2},(_,j)=>(i>>(2*t+j))&1)));
const dom=(a,b)=>{for(let t=0;t<a.length;t++){if(a[t].some((x,j)=>x!==b[t][j]))return a[t].every((x,j)=>x<=b[t][j]);}return false};
const front=xs=>xs.filter(a=>!xs.some(b=>dom(b.v,a.v))).map(a=>a.id).sort().join(",");
let cases=0,certified=0,comparisons=0,failures=0;
for(const a of V)for(const b of V)for(const c of V){cases++;const P=[{id:"a",v:a},{id:"b",v:b}],u={id:"u",v:c};if(P.some(p=>dom(p.v,c))){certified++;comparisons++;if(front(P)!==front([...P,u]))failures++;}}
let intervalCases=0,intervalCertified=0,intervalComparisons=0,intervalFailures=0;
const sets=V.flatMap((a,i)=>V.slice(i).map(b=>[a,b]));
for(const A of sets)for(const B of sets){intervalCases++;if(A.every(a=>B.every(b=>dom(a,b)))){intervalCertified++;for(const a of A)for(const b of B){intervalComparisons++;if(front([{id:"p",v:a},{id:"u",v:b}])!=="p")intervalFailures++;}}}
console.log(JSON.stringify({cases,certified,comparisons,failures,intervalCases,intervalCertified,intervalComparisons,intervalFailures},null,2));
if(failures||intervalFailures)process.exitCode=1;