// MFT-016: deterministic synthetic oracle, no normative inference.
const V=Array.from({length:9},(_,i)=>[[Math.floor(i/3),i%3],[0]]);
function d(a,b){const k=a.findIndex((t,i)=>t.some((x,j)=>x!==b[i][j]));return k>=0&&a[k].every((x,j)=>x<=b[k][j]);}
function oracle(A){return A.filter(a=>A.every(b=>{for(let i=0;i<a.v.length;i++){const signs=a.v[i].map((x,j)=>Math.sign(b.v[i][j]-x));if(signs.some(Boolean))return signs.includes(1)||!signs.includes(-1);}return true;})).map(a=>a.id).join(",");}
let cases=0,weak=0,strong=0,comparisons=0,failures=0,necessityFailures=0;
for(const a of V)for(const b of V)for(const u of V)for(const c of V)for(const e of V)for(const v of V){
 const worlds=[[a,b,u],[c,e,v]];cases++;
 const cover=worlds.every(w=>d(w[0],w[2])||d(w[1],w[2]));
 const fixed=[0,1].some(i=>worlds.every(w=>d(w[i],w[2])));
 weak+=Number(cover);strong+=Number(fixed);
 let invariant=true;
 for(const w of worlds){const A=w.map((v,id)=>({v,id}));const same=oracle(A.slice(0,2))===oracle(A);invariant&&=same;if(cover){comparisons++;failures+=Number(!same);}}
 necessityFailures+=Number(invariant!==cover);
}
// Two unknowns, two nonconstant tiers, exhaustive 16^4 vectors.
const T=Array.from({length:16},(_,i)=>[[i&1,(i>>1)&1],[(i>>2)&1,(i>>3)&1]]);
let multiCases=0,multiCertified=0,multiComparisons=0,multiFailures=0;
for(const a of T)for(const b of T)for(const u of T)for(const v of T){
 multiCases++;if(![u,v].every(x=>[a,b].some(p=>d(p,x))))continue;
 multiCertified++;const P=[{id:0,v:a},{id:1,v:b}],U=[{id:2,v:u},{id:3,v:v}];
 for(let mask=0;mask<4;mask++){multiComparisons++;multiFailures+=Number(oracle(P)!==oracle([...P,...U.filter((_,i)=>mask&(1<<i))]));}
}
const result={cases,weak,strong,additional:weak-strong,comparisons,failures,necessityFailures,multiCases,multiCertified,multiComparisons,multiFailures};
console.log(JSON.stringify(result,null,2));
if(failures||necessityFailures||multiFailures)process.exitCode=1;
