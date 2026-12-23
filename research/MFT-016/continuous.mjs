// Exact rational arithmetic, affine deficits over a closed interval.
// BigInt coefficients [intercept,slope]; rational t=[numerator,denominator].
const abs=x=>x<0n?-x:x;
function gcd(a,b){while(b){[a,b]=[b,a%b]}return abs(a)}
function rat(n,d=1n){if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g]}
const cmp=(a,b)=>{const x=a[0]*b[1]-b[0]*a[1];return x<0n?-1:x>0n?1:0};
const mid=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],2n*a[1]*b[1]);
const val=(f,t)=>f[0]*t[1]+f[1]*t[0];
function dominates(p,u,t){for(let k=0;k<p.length;k++){const a=p[k].map((f,j)=>val(f,t)-val(u[k][j],t));if(a.some(x=>x!==0n))return a.every(x=>x<=0n);}return false;}
function certify(P,U,lo=rat(0n),hi=rat(1n)){
 if(cmp(lo,hi)>0)throw Error("reversed interval");
 const all=[...P,...U];if(all.length){const shape=all[0].map(t=>t.length).join(",");for(const a of all){if(!a.length||a.map(t=>t.length).join(",")!==shape||a.some(t=>!t.length||t.some(f=>!Array.isArray(f)||f.length!==2||f.some(x=>typeof x!=="bigint")||val(f,lo)<0n||val(f,hi)<0n)))throw Error("invalid deficits");}}
 const points=[lo,hi];
 for(const p of P)for(const u of U)for(let k=0;k<p.length;k++)for(let j=0;j<p[k].length;j++){
 const [a,b]=p[k][j], [c,d]=u[k][j];if(b===d)continue;const t=rat(c-a,b-d);if(cmp(lo,t)<=0&&cmp(t,hi)<=0)points.push(t);}
 const roots=points.sort(cmp).filter((t,i,A)=>!i||cmp(t,A[i-1])!==0);
 const probes=roots.flatMap((t,i)=>i?[mid(roots[i-1],t),t]:[t]);
 for(const t of probes)for(let i=0;i<U.length;i++)if(!P.some(p=>dominates(p,U[i],t)))return {ok:false,t,index:i,probes:probes.length};
 return {ok:true,probes:probes.length};
}
// Independent scalar oracle: find intersection of closed half intervals p>=u.
function scalarOracle(P,u){
 let l=rat(0n),h=rat(1n);
 for(const p of P){const a=p[0][0][0]-u[0][0][0],b=p[0][0][1]-u[0][0][1];if(!b){if(a<0n)return true;continue;}const z=rat(-a,b);if(b>0n&&cmp(z,l)>0)l=z;if(b<0n&&cmp(z,h)<0)h=z;}
 return cmp(l,h)>0;
}
const scalar=(a,b)=>[[[BigInt(a),BigInt(b)]]];
const lines=[];for(let a=0;a<=4;a++)for(let end=0;end<=4;end++)lines.push(scalar(a,end-a));
let cases=0,certified=0,mismatches=0,negative=0,invalidWitness=0;
for(const a of lines)for(const b of lines)for(const u of lines){cases++;const r=certify([a,b],[u]);certified+=+r.ok;mismatches+=+(r.ok!==scalarOracle([a,b],u));if(!r.ok){negative++;invalidWitness+=+[a,b].some(p=>val(p[0][0],r.t)<val(u[0][0],r.t));}}
const fixtures=[
 ["switching", [scalar(0,4),scalar(4,-4)],[scalar(3,0)],true],
 ["boundaryEquality",[scalar(0,4),scalar(4,-4)],[scalar(2,0)],false],
 ["endpointEquality",[scalar(0,1)],[scalar(1,0)],false],
 ["equal",[scalar(1,0)],[scalar(1,0)],false],
 ["emptyP",[],[scalar(1,0)],false],
 ["emptyU",[],[],true],
 ["lowerTier",[[[[1n,0n]],[[0n,0n]]]],[[[[1n,0n]],[[1n,0n]]]],true],
 ["incomparable",[[[[0n,0n],[2n,0n]],[[0n,0n]]]],[[[[1n,0n],[1n,0n]],[[2n,0n]]]],false],
 ["twoUnknown",[scalar(0,4),scalar(4,-4)],[scalar(3,0),scalar(4,0)],true]
];
let fixtureFailures=0;const named=fixtures.map(([id,P,U,expected])=>{const actual=certify(P,U).ok;fixtureFailures+=+(actual!==expected);return {id,expected,actual};});
const result={cases,certified,negative,mismatches,invalidWitness,fixtureFailures,named};
console.log(JSON.stringify(result,null,2));
if(mismatches||invalidWitness||fixtureFailures)process.exitCode=1;
