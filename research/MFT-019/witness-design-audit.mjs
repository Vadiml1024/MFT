function audit(){
const G=[0,1,2,3,4],old=[[0,1,2,0,1,2],[0,1,3,0,2,4],[0,2,4,0,1,3],[1,2,3,1,2,3],[1,3,4,0,2,4],[0,2,3,1,3,4]];
function mk(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}}
function grids(seed,N){const rand=mk(seed);let tables=[];for(let i=0;i<N;i++){const t=Array(25).fill(0);for(let x of G)for(let y of G){if(x===0&&y===0)continue;t[x*5+y]=Math.max(x?t[(x-1)*5+y]:0,y?t[x*5+y-1]:0)+1+Math.floor(rand()*10);}tables.push(t);}return tables;}
function additive(seed,N){const rand=mk(seed);return Array.from({length:N},()=>{let x=[0],y=[0];for(let j=1;j<5;j++){x.push(x[j-1]+1+Math.floor(rand()*10));y.push(y[j-1]+1+Math.floor(rand()*10));}return G.flatMap(a=>G.map(b=>x[a]+y[b]));});}
const dev=grids(19061,24),test=grids(19062,48),controls=additive(19063,24);
const named=Object.fromEntries(Object.entries({additive:(x,y)=>x+y,multiplicative:(x,y)=>x+y+2*x*y,monotoneInteraction:(x,y)=>x+y+2*x*x*y,contextReversal:(x,y)=>x+y-x*y}).map(([k,f])=>[k,G.flatMap(x=>G.map(y=>f(x,y)))]));
function kind(t,[a,b,c,x,y,z]){const v=(i,j)=>t[i*5+j];const p=v(a,y)-v(b,x),q=v(b,z)-v(c,y),s=v(a,z)-v(c,x);return {strict:p>0&&q>0&&s<0,weak:p>=0&&q>=0&&s<0,strictTie:p>0&&q>0&&s===0};}
const all=[];for(let a of G)for(let b of G)for(let c of G)for(let x of G)for(let y of G)for(let z of G)all.push([a,b,c,x,y,z]);
let uncovered=new Set(dev.map((_,i)=>i)),selected=[];
for(let j=0;j<6;j++){let best=null,count=0;for(let u of all){let n=0;for(let i of uncovered)if(kind(dev[i],u).strict)n++;if(n>count){count=n;best=u;}}if(!best)break;selected.push(best);for(let i of [...uncovered])if(kind(dev[i],best).strict)uncovered.delete(i);}
function summarize(tables,family){return {tables:tables.length,strict:tables.filter(t=>family.some(u=>kind(t,u).strict)).length,weak:tables.filter(t=>family.some(u=>kind(t,u).weak)).length,strictTie:tables.filter(t=>family.some(u=>kind(t,u).strictTie)).length}}
const groups={development:dev,holdout:test,additiveControls:controls};const summaries=Object.fromEntries(Object.entries(groups).map(([k,t])=>[k,{old:summarize(t,old),selected:summarize(t,selected),exhaustive:summarize(t,all)}]));
const namedSummary=Object.fromEntries(Object.entries(named).map(([k,t])=>[k,{old:summarize([t],old),selected:summarize([t],selected),exhaustive:summarize([t],all),counts:{strict:all.filter(u=>kind(t,u).strict).length,weak:all.filter(u=>kind(t,u).weak).length,strictTie:all.filter(u=>kind(t,u).strictTie).length}}]));
if(summaries.additiveControls.exhaustive.strict||summaries.additiveControls.exhaustive.weak||summaries.additiveControls.exhaustive.strictTie)throw Error("additive false violation");
return {seeds:[19061,19062,19063],candidateCount:all.length,old,selected,summaries,namedSummary,empirical_observations:0};}
console.log(JSON.stringify(audit(),null,2));
