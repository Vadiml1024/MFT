function audit(){
let checks=0; const ok=(x)=>{if(!x)throw Error('assertion '+checks);checks++};
const dom=(a,b)=>a.every((x,i)=>x<=b[i])&&a.some((x,i)=>x<b[i]);
const front=(xs)=>xs.filter(a=>!xs.some(b=>dom(b.v,a.v)));
const max=(xs,f)=>xs.filter(a=>f(a)===Math.max(...xs.map(f)));
const models=(xs,p)=>{const safe=xs.filter(a=>a.g===0), strict=safe.filter(a=>a.v.every(x=>x===0));return [max(xs,a=>a.e-p*(a.g+a.v.reduce((s,x)=>s+x,0))),max(strict,a=>a.e),front(safe),front(xs.filter(a=>a.g<=1&&a.exception===true||a.g===0)),front(xs.map(a=>({...a,v:[a.g,...a.v]}))) ]};
let weightedBreach=0, strictEmpty=0, frontierMultiple=0, cases=0;
for(let p of [1,2,4,8])for(let e=0;e<=16;e++)for(let d=0;d<=2;d++){
 const xs=[{id:'safe',g:0,v:[d,0],e:0},{id:'risky',g:1,v:[0,0],e,exception:false},{id:'other',g:0,v:[0,1],e:0}];
 const [w,s,l,t,f]=models(xs,p);cases++;
 ok(s.every(a=>a.g===0&&a.v.every(x=>!x)));ok(l.every(a=>a.g===0));ok(t.every(a=>a.g===0));ok(f.length>0);
 if(w.some(a=>a.g))weightedBreach++;if(!s.length)strictEmpty++;if(l.length>1)frontierMultiple++;
}
let networkCases=0, infeasible=0, subsetMismatch=0;
for(let mask=0;mask<16;mask++)for(let c0=0;c0<=2;c0++)for(let c1=0;c1<=2;c1++)for(let m0=0;m0<=2;m0++)for(let m1=0;m1<=2;m1++){
 let feasible=false;const cap=[c0,c1],need=[m0,m1];
 for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)for(let c=0;c<=2;c++)for(let d=0;d<=2;d++){
 const x=[a,b,c,d];if(x.some((v,i)=>v>0&&!(mask&(1<<i))))continue;
 if(a+b<=c0&&c+d<=c1&&a+c===m0&&b+d===m1)feasible=true;
 }
 let cut=true;for(let s=1;s<4;s++){let n=0,k=0;for(let j=0;j<2;j++)if(s&(1<<j))n+=need[j];for(let i=0;i<2;i++)if([0,1].some(j=>(s&(1<<j))&&(mask&(1<<(2*i+j)))))k+=cap[i];if(n>k)cut=false;}
 networkCases++;if(!feasible)infeasible++;if(cut!==feasible)subsetMismatch++;ok(cut===feasible);
}
const allocation=[{id:'near',v:[0,1],e:10,g:0},{id:'far',v:[0,0],e:2,g:0}];ok(front(allocation)[0].id==='far');ok(max(allocation,a=>a.e)[0].id==='near');
const dilemma=[{v:[1,0]},{v:[0,1]}];ok(front(dilemma).length===2);
return {cases,weightedBreach,strictEmpty,frontierMultiple,networkCases,infeasible,subsetMismatch,checks};
}
console.log(JSON.stringify(audit(),null,2));
