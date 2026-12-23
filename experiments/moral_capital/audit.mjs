function audit(){
let checks=0,maxResidual=0;const assert=x=>{checks++;if(!x)throw Error("check "+checks)};
function step(k,a,d){let loss=d*k,gain=a*(1-k);return {next:k+gain-loss,gain,loss}}
function entropy(p){return -p.reduce((s,x)=>s+(x===0?0:x*Math.log(x)),0)/Math.log(p.length)}
for(const a of [0,.02,.08,.2,1])for(const d of [0,.04,.12,.3,1]){if(a+d>1)continue;for(const k0 of [0,.25,.5,.75,1]){let k=k0,G=0,L=0;for(let t=0;t<100;t++){let q=step(k,a,d);assert(q.next>=-1e-12&&q.next<=1+1e-12);k=q.next;G+=q.gain;L+=q.loss}let expected=a+d===0?k0:a/(a+d)+(k0-a/(a+d))*(1-a-d)**100;let e=Math.abs(k-k0-G+L);maxResidual=Math.max(maxResidual,e);assert(e<1e-10);assert(Math.abs(k-expected)<1e-12)}}
const scenarios=[];for(const [name,a,d] of [["maintenance",.08,.04],["neglect",.02,.12],["regeneration",.2,.04]]){let k=.6,series=[k];for(let t=1;t<=30;t++){k=step(k,a,t===11?.3:d).next;series.push(k)}scenarios.push({name,a,d,series,final:k})}
assert(Math.abs(entropy([.5,.5])-1)<1e-12);assert(entropy([1,0])===0);
const deficit=x=>x.reduce((s,v)=>s+Math.max(0,1-v),0);
assert(deficit([1,1])===0);assert(deficit([2,0])===1);
const reach=(edges)=>{let seen=new Set([0]);for(let t=0;t<4;t++)for(const [a,b] of edges){if(seen.has(a)||seen.has(b)){seen.add(a);seen.add(b)}}return seen.size};
assert(reach([[0,1],[1,2],[2,3]])===4);assert(reach([[0,1],[2,3]])===2);
return {checks,maxResidual,scenarios,seed:null};
}
console.log(JSON.stringify(audit(),null,2));