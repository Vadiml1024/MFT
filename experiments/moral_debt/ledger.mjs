// MFT-004 deterministic accounting prototype (integer MDU ticks; no dependencies).
function model(){
  const blank=()=>({q:new Map(),ids:new Set(),sources:new Set(),grants:new Map(),journal:[],totals:{created:0,repaid:0,forgiven:0,archived:0}});
  const key=(a,b)=>JSON.stringify([a,b]);
  const bal=(s,a,b)=>s.q.get(key(a,b))||0;
  const require=(v,m)=>{if(!v)throw Error(m)};
  const integer=(x)=>Number.isSafeInteger(x)&&x>=0;
  const plus=(x,y)=>{const v=x+y;require(integer(v),"integer overflow");return v};
  const party=(x)=>typeof x==="string"&&x.length>0;
  const two=(a,b)=>party(a)&&party(b)&&a!==b;
  function apply(s,e){
    require(party(e.id)&&!s.ids.has(e.id),"duplicate/invalid event");
    const t={q:new Map(s.q),ids:new Set(s.ids),sources:new Set(s.sources),grants:new Map([...s.grants].map(([k,v])=>[k,{...v}])),journal:s.journal.slice(),totals:{...s.totals}};
    const changes=[];
    const delta=(i,j,d)=>{require(two(i,j),"invalid dyad");const v=bal(t,i,j)+d;require(integer(v),"negative/overflow balance");if(d){if(v)t.q.set(key(i,j),v);else t.q.delete(key(i,j));changes.push({i,j,d});}};
    const count=(k,v)=>{t.totals[k]=plus(t.totals[k],v)};
    if(e.type==="delivery"){
      require(two(e.from,e.to)&&party(e.source)&&!s.sources.has(e.source),"duplicate/invalid delivery evidence id");
      require(e.permissible===true,"delivery not established permissible");
      require([e.total,e.repay,e.gift,e.other].every(integer)&&e.total>0&&plus(plus(e.repay,e.gift),e.other)===e.total,"invalid partition");
      if(e.repay>0){
        require(e.repaymentQualified===true,"repayment disputed/unqualified");
        const creditor=e.creditor;
        require(two(e.from,creditor),"invalid creditor");
        require(e.repay<=bal(t,e.from,creditor),"repayment exceeds outstanding claim");
        if(creditor!==e.to){
          const g=t.grants.get(e.authorization);
          require(g&&!g.revoked&&g.debtor===e.from&&g.creditor===creditor&&g.recipient===e.to&&g.remaining>=e.repay,"no matching forwarding authorization");
          g.remaining-=e.repay;
        }
        delta(e.from,creditor,-e.repay);count("repaid",e.repay);
      }
      if(e.gift>0){require(e.giftQualified===true,"gift disputed/unqualified");delta(e.to,e.from,e.gift);count("created",e.gift);}
      t.sources.add(e.source);
    }else if(e.type==="authorize"){
      require(two(e.debtor,e.creditor)&&two(e.debtor,e.recipient)&&e.creditor!==e.recipient&&integer(e.cap)&&e.cap>0&&e.validConsent===true,"invalid forwarding authorization");
      t.grants.set(e.id,{debtor:e.debtor,creditor:e.creditor,recipient:e.recipient,remaining:e.cap,revoked:false});
    }else if(e.type==="revoke"){
      const g=t.grants.get(e.authorization);require(g&&g.creditor===e.creditor&&e.validConsent===true&&!g.revoked,"invalid revocation");g.revoked=true;
    }else if(e.type==="forgive"||e.type==="archive"){
      require(two(e.debtor,e.creditor)&&integer(e.amount)&&e.amount>0&&e.amount<=bal(t,e.debtor,e.creditor),"invalid release amount");
      require(e.type==="forgive"?e.validConsent===true:e.claimExtinctionEstablished===true,"release not established");
      delta(e.debtor,e.creditor,-e.amount);count(e.type==="forgive"?"forgiven":"archived",e.amount);
    }else throw Error("unsupported event");
    t.ids.add(e.id);t.journal.push({event:{...e},changes});
    const sum=[...t.q.values()].reduce(plus,0);
    require(sum===t.totals.created-t.totals.repaid-t.totals.forgiven-t.totals.archived,"stock-flow mismatch");
    return t;
  }
  return {blank,bal,apply};
}
export {model};
