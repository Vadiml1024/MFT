function audit(){
let checks=0;const check=x=>{checks++;if(!x)throw Error("check "+checks)};
function run(seed,policy,r,bridge){
let s=seed>>>0;const rand=()=>((s=(Math.imul(1664525,s)+1013904223)>>>0)/4294967296);
let n=12,k=Array(n).fill(.6),total=0,worst=0,isolated=0,used=0,available=0,history=[];
for(let t=0;t<40;t++){
let need=Array.from({length:n},(_,j)=>j===11?2:rand()<.4?1:0);
let cap=k.map((v,i)=>rand()<v*(t>=15&&t<20?.5:1)?1:0);
let order=Array.from({length:n},(_,i)=>i).map(i=>[i,rand()]).sort((a,b)=>a[1]-b[1]).map(x=>x[0]);
let remaining=need.slice(),spent=Array(n).fill(0);
for(let i of order){if(!cap[i])continue;let best=-1,score=-1;
for(let j of order){if(i===j||!remaining[j])continue;let d=j===11?6:Math.min(Math.abs(i-j),n-Math.abs(i-j));if(!bridge&&j===11)continue;
let w=policy==="local"?(d<=1?1:0):policy==="equal"?1:1/(1+(d/r)**2);
if(w>0&&w*remaining[j]>score){best=j;score=w*remaining[j]}}
if(best>=0){remaining[best]--;spent[i]=1}}
let f=remaining.reduce((a,b)=>a+b,0),demand=need.reduce((a,b)=>a+b,0),u=spent.reduce((a,b)=>a+b,0),c=cap.reduce((a,b)=>a+b,0);
check(demand-f===u);check(u<=c);check(remaining.every(x=>x>=0));check(spent.every((x,i)=>x<=cap[i]));
total+=f;worst+=Math.max(...remaining);isolated+=remaining[11];used+=u;available+=c;
k=k.map(v=>v+.08*(1-v)-.04*v);check(k.every(v=>v>=0&&v<=1));history.push(f)}
return {total,worst,isolated,used,available,history}}
let rows=[];for(let bridge of [false,true])for(let r of [.5,2,8]){let sums={};for(let policy of ["local","equal","field"]){let runs=[];for(let seed=1;seed<=64;seed++)runs.push(run(seed,policy,r,bridge));sums[policy]=Object.fromEntries(["total","worst","isolated","used","available"].map(key=>[key,runs.reduce((a,b)=>a+b[key],0)/64]));}check(sums.local.available===sums.equal.available&&sums.equal.available===sums.field.available);rows.push({bridge,r,...sums})}
return {checks,rows,seeds:[1,64],periods:40}}
console.log(JSON.stringify(audit(),null,2));