// MFT-001 synthetic rule audit. No third-party dependencies.
function gate(a) {
  if (!a.feasible) return "INFEASIBLE";
  if (a.rights !== "emergency") return a.rights;
  const keys=["existing","necessary","notMeans","reduction","proportionate","authorized"];
  const values=keys.map(k=>a.conditions?.[k]);
  if(values.some(v=>v===false))return "BLOCK";
  if(values.every(v=>v===true))return "PASS";
  return "UNKNOWN";
}
function relation(a,b) {
  for (let t=0;t<a.deficits.length;t++){
    const av=a.deficits[t],bv=b.deficits[t];
    let less=false,more=false;
    for(let i=0;i<av.length;i++){if(av[i]<bv[i])less=true;if(av[i]>bv[i])more=true;}
    if(less&&more)return null;
    if(less)return -1;
    if(more)return 1;
  }
  return 0;
}
function classify(c) {
  const feasible=c.options.filter(a=>a.feasible);
  const gates=Object.fromEntries(c.options.map(a=>[a.id,gate(a)]));
  const result=(status,frontier=[],preferred=[])=>({status,frontier:frontier.map(a=>a.id).sort(),preferred:preferred.map(a=>a.id).sort(),gates,residual:Object.fromEntries(frontier.map(a=>[a.id,a.deficits]))});
  if(!feasible.length)return result("NO_FEASIBLE_ACTION");
  if(feasible.some(a=>gate(a)==="UNKNOWN"))return result("UNRESOLVED_PREMISE");
  const eligible=feasible.filter(a=>gate(a)==="PASS");
  if(!eligible.length)return result("NO_ADMISSIBLE_ACTION");
  const front=eligible.filter(a=>!eligible.some(b=>relation(b,a)===-1));
  if(front.some(a=>front.some(b=>relation(a,b)===null)))return result("UNRESOLVED_DUTY_CONFLICT",front);
  if(front.length===1)return result("REQUIRED_CHOICE",front);
  // Scalar scores are used ONLY when all options share a declared comparable scale.
  const pref=c.comparable&&front.every(a=>Number.isFinite(a.score))?front.filter(a=>a.score===Math.max(...front.map(b=>b.score))):[];
  return result("PERMITTED_SET",front,pref);
}
function alternateFrontier(options,tier=0){
  if(options.length<=1||tier===options[0].deficits.length)return options;
  // Group identical vectors at current tier and eliminate dominated groups.
  const groups=new Map();
  for(const a of options){const k=JSON.stringify(a.deficits[tier]);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(a);}
  const keys=[...groups.keys()];
  const survives=keys.filter(k=>!keys.some(j=>j!==k&&JSON.parse(j).every((v,i)=>v<=JSON.parse(k)[i])));
  return survives.flatMap(k=>alternateFrontier(groups.get(k),tier+1));
}
function verify(cases){
  let assertions=0; const assert=(p,msg)=>{assertions++;if(!p)throw Error(msg);};
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const actual=[];
  for(const c of cases){
    const r=classify(c);
    assert(r.status===c.expected.status,c.id+" status");
    assert(eq(r.frontier,c.expected.frontier.slice().sort()),c.id+" frontier");
    assert(eq(r.preferred,c.expected.preferred.slice().sort()),c.id+" preference");
    const perm=classify({...c,options:[...c.options].reverse()});
    assert(eq([r.status,r.frontier,r.preferred],[perm.status,perm.frontier,perm.preferred]),c.id+" permutation");
    const altered=classify({...c,options:c.options.map((a,i)=>({...a,score:1e12*(i+1)}))});
    assert(eq([r.status,r.frontier,r.gates],[altered.status,altered.frontier,altered.gates]),c.id+" score independence");
    if(!["NO_FEASIBLE_ACTION","NO_ADMISSIBLE_ACTION","UNRESOLVED_PREMISE"].includes(r.status)){
      const alt=alternateFrontier(c.options.filter(a=>gate(a)==="PASS")).map(a=>a.id).sort();
      assert(eq(r.frontier,alt),c.id+" alternate frontier");
    }
    actual.push({id:c.id,title:c.title,...r});
  }
  // Exhaustive checks of the finite relation for all 16 binary vectors:
  // two tiers, two distinct duty predicates per tier.
  const vals=Array.from({length:16},(_,i)=>({id:String(i),deficits:[[i&1,(i>>1)&1],[(i>>2)&1,(i>>3)&1]]}));
  for(const a of vals)for(const b of vals){
    assert((relation(a,b)===-1)===(relation(b,a)===1),"asymmetry");
    for(const c of vals){
      if(relation(a,b)===-1&&relation(b,c)===-1)assert(relation(a,c)===-1,"transitivity");
      const arr=[{...a,id:"a"},{...b,id:"b"},{...c,id:"c"}];
      const p=arr.filter(x=>!arr.some(y=>relation(y,x)===-1)).map(x=>x.id).sort();
      const q=alternateFrontier(arr).map(x=>x.id).sort();
      assert(p.length>0&&eq(p,q),"frontier agreement/nonempty");
    }
  }
  // Exhaustive ternary emergency inputs: false dominates unknown; all true passes.
  const states=[true,false,null], keys=["existing","necessary","notMeans","reduction","proportionate","authorized"];
  for(let i=0;i<729;i++){
    let j=i;const conditions={};for(const k of keys){conditions[k]=states[j%3];j=Math.floor(j/3);}
    const v=Object.values(conditions),expect=v.includes(false)?"BLOCK":v.includes(null)?"UNKNOWN":"PASS";
    assert(gate({feasible:true,rights:"emergency",conditions})===expect,"emergency ternary");
  }
  // Boolean abstraction only: five independent propositions; bundled 3 are equivalent.
  let models=0;const witnesses=[];
  for(let i=0;i<32;i++){
    const [D,R,H,F,C]=Array.from({length:5},(_,k)=>Boolean(i&(1<<k)));
    const full=D&&R&&H&&F&&C,bundled=D&&(R&&H)&&(F&&C);
    assert(full===bundled,"bundle equivalence");
    if(full)models++;
    if([D,R,H,F,C].filter(v=>!v).length===1)witnesses.push([D,R,H,F,C].findIndex(v=>!v));
  }
  assert(models===1&&new Set(witnesses).size===5,"propositional witness completeness");
  return {assertions,caseCount:cases.length,actual,exhaustive:{binaryVectors:16,triples:4096,emergencyAssignments:729,booleanAssignments:32},scope:"Synthetic rule audit; same-session role passes. No empirical or philosophical validation."};
}
import {readFileSync,writeFileSync} from "node:fs";
const cases=JSON.parse(readFileSync(new URL("./cases.json",import.meta.url),"utf8"));
const r=verify(cases);
writeFileSync(new URL("./results.json",import.meta.url),JSON.stringify(r,null,2)+"\n");
console.log(JSON.stringify({assertions:r.assertions,caseCount:r.caseCount,exhaustive:r.exhaustive},null,2));
