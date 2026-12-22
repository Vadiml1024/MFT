import {model} from "./ledger.mjs";
import {writeFileSync} from "node:fs";
function audit(){
  const {blank,bal,apply}=model();let checks=0,grid=0,accepted=0,rejected=0;
  const assert=(v,m)=>{checks++;if(!v)throw Error(m)};
  const deliver=(id,from,to,repay,gift,other=0,extra={})=>({id,source:"benefit-"+id,type:"delivery",from,to,total:repay+gift+other,repay,gift,other,creditor:to,permissible:true,repaymentQualified:true,giftQualified:true,...extra});
  // Independent algebraic oracle for one delivery: no update logic or shared delta function.
  for(let q=0;q<=6;q++)for(let p=0;p<=8;p++)for(let g=0;g<=4;g++)for(let o=0;o<=2;o++){
    if(p+g+o===0)continue;grid++;
    let s=blank();if(q)s=apply(s,deliver("seed","B","A",0,q));
    let t;try{t=apply(s,deliver("test","A","B",p,g,o));}catch(e){if(p<=q)throw e;}
    if(p>q){rejected++;assert(t===undefined,"overpayment blocked");assert(bal(s,"A","B")===q,"atomic reject");}
    else {accepted++;assert(t!==undefined,"valid delivery");assert(bal(t,"A","B")===q-p,"direct balance");assert(bal(t,"B","A")===g,"reverse balance");assert([...t.q.values()].reduce((a,b)=>a+b,0)===q-p+g,"aggregate balance");assert(bal(s,"A","B")===q,"immutable input");}
  }
  const ev=[
    deliver("e1","B","A",0,100),
    deliver("e2","A","B",40,0),
    {id:"e3",type:"authorize",debtor:"A",creditor:"B",recipient:"C",cap:30,validConsent:true},
    deliver("e4","A","C",20,0,0,{creditor:"B",authorization:"e3"}),
    {id:"e5",type:"forgive",debtor:"A",creditor:"B",amount:10,validConsent:true},
    deliver("e6","A","B",30,10),
    deliver("e7","B","A",0,4),
    {id:"e8",type:"archive",debtor:"A",creditor:"B",amount:4,claimExtinctionEstablished:true}
  ];
  let s=blank();const trajectory=[];
  const expected=[[100,0],[60,0],[60,0],[40,0],[30,0],[0,10],[4,10],[0,10]];
  for(let i=0;i<ev.length;i++){
    s=apply(s,ev[i]);const e=ev[i];
    assert(bal(s,"A","B")===expected[i][0]&&bal(s,"B","A")===expected[i][1],"fixture balance");
    assert(bal(s,"C","A")===0,"no forwarding double credit");
    trajectory.push({id:e.id,AB:bal(s,"A","B"),BA:bal(s,"B","A"),CA:bal(s,"C","A"),totals:{...s.totals}});
  }
  // Alternate reconstruction from original event categories, not the primary journal deltas.
  const oracle={};
  function bump(i,j,x){const k=JSON.stringify([i,j]);oracle[k]=(oracle[k]||0)+x;}
  for(const e of ev){
    if(e.type==="delivery"){bump(e.from,e.creditor,-e.repay);bump(e.to,e.from,e.gift);}
    if(e.type==="forgive"||e.type==="archive")bump(e.debtor,e.creditor,-e.amount);
  }
  for(const i of ["A","B","C"])for(const j of ["A","B","C"])if(i!==j)assert(bal(s,i,j)===(oracle[JSON.stringify([i,j])]||0),"event reconstruction");
  assert(s.totals.created===114&&s.totals.repaid===90&&s.totals.forgiven===10&&s.totals.archived===4,"stock flow totals");
  const bad=(st,e,label)=>{const prior=JSON.stringify([...st.q]);let rejected=false;try{apply(st,e)}catch{rejected=true}assert(rejected,label);assert(prior===JSON.stringify([...st.q]),"atomic "+label);};
  let t=blank();t=apply(t,deliver("base","B","A",0,50));
  bad(t,deliver("base","B","A",0,50),"event replay");
  bad(t,deliver("alias","B","A",0,50,0,{source:"benefit-base"}),"source replay");
  bad(t,deliver("badgift","B","A",0,5,0,{giftQualified:null}),"unknown gift");
  bad(t,deliver("badgift2","B","A",0,5,0,{giftQualified:false}),"ineligible gift");
  bad(t,deliver("badpartition","A","B",5,0,0,{total:4}),"partition");
  bad(t,deliver("badrepay","A","B",5,0,0,{repaymentQualified:false}),"unqualified payment");
  bad(t,deliver("badforward","A","C",5,0,0,{creditor:"B"}),"unauthorized forwarding");
  bad(t,{id:"badforgive",type:"forgive",debtor:"A",creditor:"B",amount:1,validConsent:false},"unauthorized forgiveness");
  bad(t,{id:"badarchive",type:"archive",debtor:"A",creditor:"B",amount:1,claimExtinctionEstablished:false},"automatic inheritance/closure disallowed");
  bad(t,{id:"inherit",type:"transfer",debtor:"A",creditor:"B",successor:"C",amount:5},"no transfer opcode");
  t=apply(t,{id:"auth",type:"authorize",debtor:"A",creditor:"B",recipient:"C",cap:10,validConsent:true});
  t=apply(t,deliver("fwd","A","C",7,0,0,{creditor:"B",authorization:"auth"}));
  bad(t,deliver("overcap","A","C",4,0,0,{creditor:"B",authorization:"auth"}),"cap");
  t=apply(t,{id:"revoke",type:"revoke",authorization:"auth",creditor:"B",validConsent:true});
  bad(t,deliver("afterrevoke","A","C",1,0,0,{creditor:"B",authorization:"auth"}),"revocation");
  const z=apply(t,deliver("free","B","A",0,0,8,{giftQualified:false}));assert(bal(z,"A","B")===43,"non-debt assistance");
  // Cycle: each independent qualified gift creates a distinct claim, not nettable by graph cancellation.
  let cycle=blank();for(const [id,f,to] of [["c1","A","B"],["c2","B","C"],["c3","C","A"]])cycle=apply(cycle,deliver(id,f,to,0,10));assert(cycle.q.size===3&&cycle.totals.created===30,"cycle preserved");
  // Saturation alternatives with same half-weight at Q0.
  const Q0=20,delta=2;const kernels={
    rational:q=>delta*q/(Q0+q), exponential:q=>delta*(1-Math.exp(-Math.LN2*q/Q0)),
    linear:q=>delta*q/(2*Q0), caplinear:q=>Math.min(delta,delta*q/(2*Q0))
  };
  const saturation=[0,5,20,40,100,200].map(q=>({q,...Object.fromEntries(Object.entries(kernels).map(([k,f])=>[k,f(q)]))}));
  for(const f of Object.values(kernels)){assert(Math.abs(f(20)-1)<1e-12,"half anchor");assert(f(0)===0,"origin");}
  for(let q=0;q<100;q++){assert(kernels.rational(q)<=kernels.rational(q+1)&&kernels.rational(q)<2,"bounded monotone");assert(Math.abs(kernels.rational(q)-2*(3*q)/(60+3*q))<1e-12,"MDU scale invariance");}
  const stewardship=[];let stock=100;for(let g=0;g<4;g++){const start=stock,investment=12,loss=10;stock=start+investment-loss;stewardship.push({generation:g,start,investment,loss,end:stock});}
  assert(stock===108,"stewardship example");
  return {checks,grid,accepted,rejected,trajectory,saturation,stewardship,scope:"Deterministic synthetic ledger audit; no moral measurements or empirical estimates."};
}
const result=audit();
writeFileSync(new URL("./results.json",import.meta.url),JSON.stringify(result,null,2)+"\n");
console.log(JSON.stringify(result,null,2));
