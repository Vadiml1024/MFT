// Matched synthetic comparison: same admissibility, deficits and information.
// Exact discrete world representation; no ethical ground truth.
const V=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
const dom=(a,b)=>a.every((x,j)=>x<=b[j])&&a.some((x,j)=>x<b[j]);
const front=A=>A.filter(a=>!A.some(b=>dom(b.v,a.v))).map(a=>a.id).join(",");
let cases=0,strict=0,fixed=0,pointwise=0,robustPluralist=0,mismatches=0,unsafe=0,commonEmpty=0;
for(const a of V)for(const b of V)for(const u of V)for(const c of V)for(const d of V)for(const v of V){
 const W=[[a,b,u],[c,d,v]].map(w=>w.map((v,id)=>({v,id})));
 cases++;
 // Strict gate policy always abstains on this fixture (one unknown).
 const old=[0,1].some(i=>W.every(w=>dom(w[i].v,w[2].v)));
 const next=W.every(w=>w.slice(0,2).some(p=>dom(p.v,w[2].v)));
 // Matched generic robust Pareto architecture enumerates all gate completions.
 const rival=W.every(w=>front(w.slice(0,2))===front(w));
 fixed+=+old;pointwise+=+next;robustPluralist+=+rival;mismatches+=+(next!==rival);
 if(next){unsafe+=+W.some(w=>front(w.slice(0,2))!==front(w));const fs=W.map(w=>front(w.slice(0,2)).split(","));commonEmpty+=+!fs[0].some(id=>fs[1].includes(id));}
}
const result={cases,strict,fixed,pointwise,robustPluralist,mismatches,unsafe,commonEmpty};
console.log(JSON.stringify(result,null,2));
if(mismatches||unsafe)process.exitCode=1;
