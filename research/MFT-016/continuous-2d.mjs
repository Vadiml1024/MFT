// Exact 2D affine certificate on [0,1]^2. BigInt homogeneous points.
const abs=x=>x<0n?-x:x;
function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a)}
function point(x,y,z){if(z<0n){x=-x;y=-y;z=-z}const g=gcd(gcd(x,y),z);return [x/g,y/g,z/g]}
const key=p=>p.join(",");
const dot=(a,p)=>a[0]*p[2]+a[1]*p[0]+a[2]*p[1];
function cross(a,b){const z=a[1]*b[2]-a[2]*b[1];return z===0n?null:point(a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0],z)}
const sub=(a,b)=>a.map((v,i)=>v-b[i]);
const inside=p=>p[0]>=0n&&p[1]>=0n&&p[0]<=p[2]&&p[1]<=p[2];
const avg=(a,b)=>point(a[0]*b[2]+b[0]*a[2],a[1]*b[2]+b[1]*a[2],2n*a[2]*b[2]);
function dom(p,u,x){for(let k=0;k<p.length;k++){const s=p[k].map((f,j)=>dot(sub(f,u[k][j]),x));if(s.some(v=>v!==0n))return s.every(v=>v<=0n)}return false}
function certify(P,U){
 const corners=[[0n,0n,1n],[1n,0n,1n],[0n,1n,1n],[1n,1n,1n]];
 const all=[...P,...U];if(all.length){const shape=all[0].map(t=>t.length).join(",");for(const a of all){if(!a.length||a.map(t=>t.length).join(",")!==shape||a.some(t=>!t.length||t.some(f=>!Array.isArray(f)||f.length!==3||f.some(x=>typeof x!=="bigint")||corners.some(p=>dot(f,p)<0n))))throw Error("invalid deficits")}}
 const L=[[0n,1n,0n],[-1n,1n,0n],[0n,0n,1n],[-1n,0n,1n]];
 for(const p of P)for(const u of U)for(let k=0;k<p.length;k++)for(let j=0;j<p[k].length;j++){const f=sub(p[k][j],u[k][j]);if(f[1]||f[2])L.push(f)}
 const vertices=new Map(corners.map(p=>[key(p),p]));
 for(let i=0;i<L.length;i++)for(let j=0;j<i;j++){const p=cross(L[i],L[j]);if(p&&inside(p))vertices.set(key(p),p)}
 const V=[...vertices.values()], probes=new Map(vertices);
 // All pair midpoints cover edges; all noncollinear triple barycenters cover faces.
 for(let i=0;i<V.length;i++)for(let j=0;j<i;j++){
 const a=V[i],b=V[j];const m=avg(a,b);probes.set(key(m),m);
 for(let k=0;k<j;k++){const c=V[k];const q=point(a[0]*b[2]*c[2]+b[0]*a[2]*c[2]+c[0]*a[2]*b[2],a[1]*b[2]*c[2]+b[1]*a[2]*c[2]+c[1]*a[2]*b[2],3n*a[2]*b[2]*c[2]);probes.set(key(q),q)}
 }
 for(const x of probes.values())for(let i=0;i<U.length;i++)if(!P.some(p=>dom(p,U[i],x)))return {ok:false,x,index:i,vertices:V.length,probes:probes.size};
 return {ok:true,vertices:V.length,probes:probes.size};
}
const s=(a,b,c)=>[[[BigInt(a),BigInt(b),BigInt(c)]]];
// Independent scalar oracle: clip square by closed halfplanes p-u>=0.
// Exact segment intersections via homogeneous coordinates; retain degenerate points/segments.
function scalarOracle(P,u){
 let Q=[[0n,0n,1n],[1n,0n,1n],[1n,1n,1n],[0n,1n,1n]];
 for(const p of P){const f=sub(p[0][0],u[0][0]);const R=[];
 for(let i=0;i<Q.length;i++){const a=Q[i],b=Q[(i+1)%Q.length],v=dot(f,a),w=dot(f,b);if(v>=0n)R.push(a);
 if((v<0n&&w>0n)||(v>0n&&w<0n))R.push(point(v*b[0]-w*a[0],v*b[1]-w*a[1],v*b[2]-w*a[2]));}
 Q=[...new Map(R.map(p=>[key(p),p])).values()];if(!Q.length)return true;
 }return Q.length===0;
}
const A=[];for(let a=0;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)if([a,a+b,a+c,a+b+c].every(x=>x>=0&&x<=2))A.push(s(a,b,c));
let cases=0,certified=0,mismatches=0,badWitness=0,maxProbes=0;
for(const a of A)for(const b of A)for(const u of A){const P=[a,b];const r=certify(P,[u]);cases++;certified+=+r.ok;mismatches+=+(r.ok!==scalarOracle(P,u));if(!r.ok)badWitness+=+P.some(p=>dot(sub(p[0][0],u[0][0]),r.x)<0n);maxProbes=Math.max(maxProbes,r.probes)}
const fixtures=[
 ["switching2D",[s(0,4,0),s(4,-4,0),s(0,0,4),s(4,0,-4)],[s(3,0,0)],true],
 ["isolatedEquality",[s(0,4,0),s(4,-4,0),s(0,0,4),s(4,0,-4)],[s(2,0,0)],false],
 ["edgeEquality",[s(0,1,0)],[s(1,0,0)],false],
 ["cornerEquality",[s(0,1,1)],[s(2,0,0)],false],
 ["emptyP",[],[s(1,0,0)],false],
 ["emptyU",[],[],true],
 ["multiUnknown",[s(0,4,0),s(4,-4,0)],[s(3,0,0),s(4,0,0)],true],
 ["lowerTier",[[[[1n,0n,0n]],[[0n,0n,0n]]]],[[[[1n,0n,0n]],[[1n,0n,0n]]]],true],
 ["incomparable",[[[[0n,0n,0n],[2n,0n,0n]],[[0n,0n,0n]]]],[[[[1n,0n,0n],[1n,0n,0n]],[[2n,0n,0n]]]],false]
];
let fixtureFailures=0;const named=fixtures.map(([id,P,U,expected])=>{const actual=certify(P,U).ok;fixtureFailures+=+(actual!==expected);return {id,expected,actual}});
const result={lines:A.length,cases,certified,rejected:cases-certified,mismatches,badWitness,maxProbes,fixtureFailures,named};
console.log(JSON.stringify(result,null,2));
if(mismatches||badWitness||fixtureFailures)process.exitCode=1;
