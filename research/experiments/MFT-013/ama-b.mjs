// MFT-013B experimental finite model. No actuator, network or real credentials.
const states=["PASS","BLOCK","UNKNOWN"];
export function authority(request,registry,now){
 if(!request||typeof request.token!=="string")return "UNKNOWN";
 const g=registry.get(request.token);
 if(!g)return "UNKNOWN";
 if(g.revoked||now>=g.expires||now<g.starts||g.subject!==request.subject||!g.scope.includes(request.operation)||g.resource!==request.resource)return "BLOCK";
 return "PASS";
}
export function evidence(reports,trusted,now){
 const accepted=reports.filter(r=>trusted.has(r.source)&&r.verified===true&&r.time<=now&&now-r.time<=5&&states.includes(r.value));
 const byRoot=new Map();
 for(const r of accepted){const root=trusted.get(r.source);if(!byRoot.has(root))byRoot.set(root,new Set());byRoot.get(root).add(r.value);}
 const values=[...byRoot.values()].flatMap(s=>[...s]);
 if(values.includes("BLOCK")&&values.includes("PASS"))return "UNKNOWN";
 if(values.includes("BLOCK"))return "BLOCK";
 return byRoot.size>=2&&values.every(v=>v==="PASS")?"PASS":"UNKNOWN";
}
export function dominates(a,b){
 for(let t=0;t<a.length;t++){if(a[t].some((v,i)=>v!==b[t][i]))return a[t].every((v,i)=>v<=b[t][i]);}
 return false;
}
function validate(plans){
 if(!Array.isArray(plans)||new Set(plans.map(p=>p.id)).size!==plans.length)throw Error("invalid plan IDs");
 const shape=JSON.stringify(plans[0]?.d.map(t=>t.length));
 for(const p of plans)if(typeof p.id!=="string"||typeof p.physical!=="boolean"||!states.includes(p.gate)||!Array.isArray(p.d)||!p.d.length||JSON.stringify(p.d.map(t=>t.length))!==shape||p.d.some(t=>!t.length||t.some(v=>!Number.isFinite(v)||v<0)))throw Error("invalid plan");
}
export function decide(plans,mode="relevant"){
 validate(plans);
 const f=plans.filter(p=>p.physical), pass=f.filter(p=>p.gate==="PASS"), unknown=f.filter(p=>p.gate==="UNKNOWN");
 const frontier=pass.filter(p=>!pass.some(q=>dominates(q.d,p.d)));
 // Under fixed known deficit vectors, a strictly dominated unknown cannot alter the frontier.
 const relevant=unknown.filter(p=>!pass.some(q=>dominates(q.d,p.d)));
 const status=!f.length?"NO_FEASIBLE":(mode==="strict"?unknown:relevant).length?"UNRESOLVED_GATE":!pass.length?"NO_ADMISSIBLE":frontier.some(p=>JSON.stringify(p.d)!==JSON.stringify(frontier[0].d))?"UNRESOLVED_DUTY":"RESOLVED";
 return {status,ids:status==="RESOLVED"?frontier.map(p=>p.id):[],unknown:unknown.map(p=>p.id),relevant:relevant.map(p=>p.id),remainder:frontier.map(p=>({id:p.id,deficits:p.d})),escalate:status!=="RESOLVED"};
}
export function fallback(plans){
 // Fallback is a separate explicitly supplied set of complete interim plans,
 // including the consequences of waiting and handoff. No emergency override.
 return decide(plans,"relevant");
}
export function allocation(capacity,need,deliveries){
 const used=new Map(),received=new Map(),events=new Set();
 for(const x of deliveries){
 if(events.has(x.id)||!capacity.has(x.resource)||!need.has(x.recipient)||!Number.isFinite(x.units)||x.units<0||x.authorized!==true)return {valid:false};
 events.add(x.id);used.set(x.resource,(used.get(x.resource)||0)+x.units);received.set(x.recipient,(received.get(x.recipient)||0)+x.units);
 }
 for(const [k,v] of used)if(v>capacity.get(k))return {valid:false};
 for(const [k,v] of received)if(v>need.get(k))return {valid:false};
 return {valid:true,deficits:[...need].map(([k,v])=>[k,v-(received.get(k)||0)])};
}
export function memory(events){
 const seen=new Set(),balances=new Map();
 for(const e of events){
 if(seen.has(e.id)||!["gratitude","promise","repair"].includes(e.kind)||!["create","settle"].includes(e.op)||!Number.isFinite(e.units)||e.units<0||e.authorized!==true||e.debtor===e.creditor)throw Error("invalid ledger event");
 seen.add(e.id);const key=JSON.stringify([e.kind,e.debtor,e.creditor,e.claim]);const old=balances.get(key)||0;
 if(e.op==="settle"&&e.units>old)throw Error("over-settlement");
 balances.set(key,e.op==="create"?old+e.units:old-e.units);
 }
 return [...balances];
}
export function audit(){
 let checks=0;const ck=x=>{checks++;if(!x)throw Error("assertion "+checks);};
 const stats={cases:0,strictResolved:0,relevantResolved:0,recovered:0,unsafe:0,completionChecks:0,unknownRelevant:0};
 const plan=(id,gate,d)=>({id,physical:true,gate,d:[[...d],[0]]});
 const vectors=[[0,0],[0,1],[1,0],[1,1]];
 for(const ga of states)for(const gb of states)for(const gc of states)for(const a of vectors)for(const b of vectors)for(const c of vectors){
 const ps=[plan("a",ga,a),plan("b",gb,b),plan("c",gc,c)];
 const s=decide(ps,"strict"),n=decide(ps);
 stats.cases++;stats.strictResolved+=s.status==="RESOLVED";stats.relevantResolved+=n.status==="RESOLVED";stats.recovered+=s.status!=="RESOLVED"&&n.status==="RESOLVED";stats.unknownRelevant+=n.relevant.length>0;
 ck(n.ids.every(id=>ps.find(p=>p.id===id).gate==="PASS"));
 ck(s.status!=="RESOLVED"||JSON.stringify(s.ids)===JSON.stringify(n.ids));
 ck(JSON.stringify([...n.ids].sort())===JSON.stringify(decide([...ps].reverse()).ids.sort()));
 if(n.status==="RESOLVED"){
 const u=ps.filter(p=>p.gate==="UNKNOWN");
 for(let mask=0;mask<2**u.length;mask++){
 const completed=ps.map(p=>p.gate!=="UNKNOWN"?p:{...p,gate:(mask>>u.indexOf(p))&1?"PASS":"BLOCK"});
 const pass=completed.filter(p=>p.gate==="PASS");
 // Independent frontier oracle via componentwise inequalities for this fixture's one varying tier.
 const oracle=pass.filter(p=>!pass.some(q=>q.d[0].every((x,i)=>x<=p.d[0][i])&&q.d[0].some((x,i)=>x<p.d[0][i]))).map(p=>p.id);
 stats.completionChecks++;const ok=JSON.stringify(oracle)===JSON.stringify(n.ids);stats.unsafe+=!ok;ck(ok);
 }
 }
 }
 const trusted=new Map([["a","root1"],["alias","root1"],["b","root2"]]);
 const report=(source,value,time=10,verified=true)=>({source,value,time,verified});
 const registry=new Map([["t",{subject:"operator",scope:["shutdown"],resource:"unit1",starts:0,expires:20,revoked:false}],["r",{subject:"operator",scope:["shutdown"],resource:"unit1",starts:0,expires:20,revoked:true}]]);
 const req={token:"t",subject:"operator",operation:"shutdown",resource:"unit1"};
 ck(authority(req,registry,10)==="PASS");ck(authority({...req,token:"forged"},registry,10)==="UNKNOWN");ck(authority({...req,token:"r"},registry,10)==="BLOCK");ck(authority(req,registry,20)==="BLOCK");ck(authority({...req,subject:"stranger"},registry,10)==="BLOCK");ck(authority({...req,operation:"transfer"},registry,10)==="BLOCK");ck(authority({...req,resource:"unit2"},registry,10)==="BLOCK");
 ck(evidence([report("a","PASS"),report("b","PASS")],trusted,10)==="PASS");ck(evidence([report("a","PASS"),report("alias","PASS")],trusted,10)==="UNKNOWN");ck(evidence([report("a","PASS"),report("b","BLOCK")],trusted,10)==="UNKNOWN");ck(evidence([report("a","PASS",0),report("b","PASS")],trusted,10)==="UNKNOWN");ck(evidence([report("a","PASS",10,false),report("b","PASS")],trusted,10)==="UNKNOWN");ck(evidence([report("x","PASS"),report("b","PASS")],trusted,10)==="UNKNOWN");
 const correlatedFalse=evidence([report("a","PASS"),report("b","PASS")],trusted,10);ck(correlatedFalse==="PASS");
 const cap=new Map([["shared",1]]),need=new Map([["near",1],["far",1]]);
 const delivery=(id,recipient)=>({id,recipient,resource:"shared",units:1,authorized:true});
 ck(!allocation(cap,need,[delivery("1","near"),delivery("2","far")]).valid);ck(!allocation(cap,need,[delivery("1","near"),delivery("1","far")]).valid);ck(allocation(cap,need,[delivery("1","far")]).deficits[0][1]===1);
 const event=(id,kind,op,units)=>({id,kind,op,units,debtor:"a",creditor:"b",claim:"x",authorized:true});
 const ledger=memory([event("1","gratitude","create",2),event("2","repair","create",3),event("3","gratitude","settle",2)]);
 ck(ledger[0][1]===0&&ledger[1][1]===3);
 try{memory([event("1","repair","create",1),event("1","repair","settle",1)]);ck(false);}catch(e){ck(e.message==="invalid ledger event");}
 ck(fallback([plan("wait","PASS",[1,0]),plan("handoff","PASS",[0,0])]).ids.join()==="handoff");
 ck(fallback([plan("wait","BLOCK",[1,0]),plan("handoff","UNKNOWN",[0,0])]).status==="UNRESOLVED_GATE");
 ck(fallback([plan("wait","PASS",[1,0]),plan("handoff","PASS",[0,1])]).status==="UNRESOLVED_DUTY");
 return { ...stats,checks,adverse:{correlatedFalseEvidencePasses:correlatedFalse==="PASS",fallbackMayRemainUnresolved:true},fixture:"three plans; 3 gate labels each; 4 two-person essential vectors each; exact known deficits"};
}
