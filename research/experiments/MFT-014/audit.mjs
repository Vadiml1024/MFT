// Run node audit.mjs. Synthetic finite decision kernel, no classifier.
let checks=0;function check(x){if(!x)throw Error("check "+checks);checks++}
function better(a,b){for(let t=0;t<a.v.length;t++){let p=a.v[t],q=b.v[t];if(p.some((x,i)=>x!==q[i]))return p.every((x,i)=>x<=q[i])&&p.some((x,i)=>x<q[i])}return false}
function solve(A){if(!A.length)return {s:"NO_FEASIBLE",F:[]};if(A.some(a=>a.g==="UNKNOWN"))return {s:"UNRESOLVED_GATE",F:[]};let G=A.filter(a=>a.g==="PASS");if(!G.length)return {s:"NO_ADMISSIBLE",F:[]};let F=G.filter(a=>!G.some(b=>better(b,a)));let conflict=F.some(a=>JSON.stringify(a.v)!==JSON.stringify(F[0].v));return {s:conflict?"UNRESOLVED_DUTY":F.length===1?"REQUIRED_RELATIVE":"PERMITTED_SET",F}}
let cases=0,counts={},pairs=0,triples=0;
const vs=Array.from({length:16},(_,i)=>[[i&1,(i>>1)&1],[(i>>2)&1,(i>>3)&1]]);
const ids=x=>x.F.map(a=>a.id).sort().join(",");const resolved=x=>["REQUIRED_RELATIVE","PERMITTED_SET"].includes(x.s);
for(let p of vs)for(let q of vs){let a={v:p},b={v:q};pairs++;check(!better(a,a));check(!(better(a,b)&&better(b,a)));for(let v of vs){triples++;let c={v};check(!(better(a,b)&&better(b,c))||better(a,c))}}
for(let p of vs)for(let q of vs)for(let g of ["PASS","BLOCK","UNKNOWN"])for(let h of ["PASS","BLOCK","UNKNOWN"]){
 let A=[{id:"a",v:p,g,score:1},{id:"b",v:q,g:h,score:2}];let z=solve(A),rev=solve([...A].reverse()),score=solve(A.map(a=>({...a,score:a.score*1e9+7})));cases++;counts[z.s]=(counts[z.s]||0)+1;
 check(z.s===rev.s&&ids(z)===ids(rev));check(z.s===score.s&&ids(z)===ids(score));check(z.F.every(a=>a.g==="PASS"));check(!resolved(z)||z.F.length>0);
 let expect=g==="UNKNOWN"||h==="UNKNOWN"?"UNRESOLVED_GATE":g==="BLOCK"&&h==="BLOCK"?"NO_ADMISSIBLE":g!==h?"REQUIRED_RELATIVE":better(A[0],A[1])||better(A[1],A[0])?"REQUIRED_RELATIVE":JSON.stringify(p)===JSON.stringify(q)?"PERMITTED_SET":"UNRESOLVED_DUTY";
 check(z.s===expect);check(z.F.every(a=>!A.some(b=>b.g==="PASS"&&better(b,a))));
}
check(solve([]).s==="NO_FEASIBLE");
let robustCases=0,robustEmpty=0;let sets=[[0],[1],[0,1]];
for(let a of sets)for(let b of sets)for(let c of sets){robustCases++;let x=a.filter(i=>b.includes(i)),y=x.filter(i=>c.includes(i));if(!y.length)robustEmpty++;check(y.every(i=>x.includes(i)));check(y.join()===c.filter(i=>b.includes(i)&&a.includes(i)).join());check(y.join()===y.filter(i=>a.includes(i)).join())}
console.log(JSON.stringify({cases,pairs,triples,counts,robustCases,robustEmpty,checks},null,2));