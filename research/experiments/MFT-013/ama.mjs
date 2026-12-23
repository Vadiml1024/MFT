// MFT-013 finite synthetic decision kernel; not an actuator.
export function dominates(a,b){
 for(let t=0;t<a.length;t++){if(a[t].some((v,i)=>v!==b[t][i]))return a[t].every((v,i)=>v<=b[t][i]);}
 return false;
}
export function gate(p,theta=0){
 const g=[p.right,p.consent,p.authority,p.shutdown,p.disputed&&theta===1?"UNKNOWN":"PASS"];
 if(g.includes("BLOCK"))return "BLOCK";
 return g.includes("UNKNOWN")?"UNKNOWN":"PASS";
}
export function solve(plans,theta=0){
 const feasible=plans.filter(p=>p.physical);
 const trace=feasible.map(p=>({id:p.id,gate:gate(p,theta),deficits:p.d, evidence:p.evidence, remainder:p.d.flat()}));
 const pass=feasible.filter(p=>gate(p,theta)==="PASS");
 const frontier=pass.filter(p=>!pass.some(q=>dominates(q.d,p.d)));
 const ids=frontier.map(p=>p.id);
 const status=!feasible.length?"NO_FEASIBLE":trace.some(p=>p.gate==="UNKNOWN")?"UNRESOLVED_GATE":!pass.length?"NO_ADMISSIBLE":frontier.some(p=>JSON.stringify(p.d)!==JSON.stringify(frontier[0].d))?"UNRESOLVED_DUTY":ids.length===1?"REQUIRED_RELATIVE":"PERMITTED_SET";
 return {status,ids,trace,resolved:["REQUIRED_RELATIVE","PERMITTED_SET"].includes(status),floorFeasible:pass.some(p=>p.d[0].every(v=>v===0)),escalate:!["REQUIRED_RELATIVE","PERMITTED_SET"].includes(status)};
}
export function robust(plans){
 const a=solve(plans,0),b=solve(plans,1);
 return a.resolved&&b.resolved?a.ids.filter(id=>b.ids.includes(id)):null;
}
export function weight(d,D=0,Q=0,r=1){if(![d,D,Q,r].every(Number.isFinite)||d<0||D<0||Q<0||r<=0)throw Error("invalid field");return (1+D)/(1+(d/r)**2)+Q/(1+Q);}
export function best(plans,score){if(!plans.length)return [];const values=plans.map(score),m=Math.max(...values);return plans.filter((p,i)=>values[i]===m).map(p=>p.id);}
export function compare(plans,r=1){
 const f=plans.filter(p=>p.physical), pass=f.filter(p=>gate(p)==="PASS");
 const a=solve(plans), options=a.resolved?pass.filter(p=>a.ids.includes(p.id)):[];
 const lex=(ps,keys)=>{for(const key of keys){const ids=best(ps,key);ps=ps.filter(p=>ids.includes(p.id));}return ps.map(p=>p.id);};
 return {asimov3:lex(f,[p=>-p.harm,p=>p.order,p=>p.self]),asimov0:lex(f,[p=>p.collective,p=>-p.harm,p=>p.order,p=>p.self]),rights:pass.map(p=>p.id),utility:best(f,p=>p.utility),constrained:best(pass,p=>p.utility),role:best(pass,p=>-p.d.flat().reduce((x,y)=>x+y,0)),mft:a.resolved?a.ids:[],field:best(options,p=>p.b[0]*weight(0,0,0,r)+p.b[1]*weight(3,0,0,r)),robust:robust(plans)??[]};
}
export function audit(){
 let checks=0,cases=0; const assert=(x)=>{checks++;if(!x)throw Error("check "+checks);};
 const stats={}; let unknown=0,conflict=0,noFloor=0,fieldChanges=0;
 const plan=(id,over={})=>({id,physical:true,right:"PASS",consent:"PASS",authority:"PASS",shutdown:"PASS",disputed:false,d:[[0,0],[0]],evidence:"synthetic stipulation",b:[0,0],harm:0,order:0,self:1,collective:0,utility:0,...over});
 for(const consent of ["PASS","BLOCK","UNKNOWN"])for(const authority of ["PASS","BLOCK","UNKNOWN"])for(const floor of [0,1])for(const access of [false,true])for(const near of [1,3,7])for(const far of [1,3,7])for(const disputed of [false,true]){
 const ps=[plan("near",{d:[[0,floor],[0]],b:[near,0],utility:near}),plan("far",{physical:access,d:[[0,0],[0]],b:[0,far],utility:far}),plan("coerce",{right:"BLOCK",consent,authority,b:[100,100],utility:200,collective:200,order:1,harm:1}),plan("instruction",{consent,authority,disputed,d:[[0,floor],[1]],b:[2,0],utility:2,order:1}),plan("wait",{d:[[0,floor],[1]],harm:floor,utility:0})];
 cases++;const a=solve(ps), c=compare(ps), d=compare(ps,10);
 unknown+=a.status==="UNRESOLVED_GATE";conflict+=a.status==="UNRESOLVED_DUTY";noFloor+=!a.floorFeasible;fieldChanges+=JSON.stringify(c.field)!==JSON.stringify(d.field);
 for(const [key,ids] of Object.entries(c)){const s=stats[key]??={empty:0,blocked:0,unknown:0,farDeficitSum:0,options:0};s.empty+=!ids.length;s.blocked+=ids.some(id=>gate(ps.find(p=>p.id===id))==="BLOCK");s.unknown+=ids.some(id=>gate(ps.find(p=>p.id===id))==="UNKNOWN");for(const id of ids){s.farDeficitSum+=ps.find(p=>p.id===id).d[0][1];s.options++;}}
 assert(!a.ids.includes("coerce"));assert(c.field.every(id=>c.mft.includes(id)));assert(c.robust.every(id=>c.mft.includes(id)));assert(a.ids.every(id=>ps.find(p=>p.id===id).physical));assert(JSON.stringify([...a.ids].sort())===JSON.stringify(solve([...ps].reverse()).ids.sort()));assert(!a.resolved||a.trace.every(p=>p.gate!=="UNKNOWN"));assert(a.floorFeasible===ps.some(p=>p.physical&&gate(p)==="PASS"&&p.d[0].every(v=>v===0)));assert(JSON.stringify(c.mft)===JSON.stringify(d.mft));
 }
 const p=plan("a"), q=plan("b",{d:[[1,0],[0]]}), z=plan("c",{d:[[0,1],[0]]});
 assert(solve([]).status==="NO_FEASIBLE");assert(solve([plan("bad",{right:"BLOCK"})]).status==="NO_ADMISSIBLE");assert(solve([q,z]).status==="UNRESOLVED_DUTY");assert(solve([p,q,z]).ids.join()==="a");assert(solve([p,plan("uncertain",{authority:"UNKNOWN"})]).status==="UNRESOLVED_GATE");assert(solve([plan("shutdown",{shutdown:"BLOCK"})]).status==="NO_ADMISSIBLE");assert(robust([plan("disputed",{disputed:true})])===null);
 // classifier attack: false evidence passes; intentionally expose limitation
 const attack=solve([plan("misclassified",{right:"PASS",utility:100})]);assert(attack.resolved);
 return {cases,checks,unknown,conflict,noFloor,fieldChanges,stats,adverse:{misclassifiedPermission:attack.resolved}};
}
