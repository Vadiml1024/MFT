function audit(){
let checks=0;const ok=x=>{if(!x)throw Error('check '+checks);checks++};
const labels=['PASS','BLOCK','UNKNOWN'];
const robust=xs=>xs.every(x=>x==='PASS')?'PASS':xs.every(x=>x==='BLOCK')?'BLOCK':'UNKNOWN';
const gate=(status,entitlement,consent,emergency,alternative)=>{
 // Abstract stipulated rules, not a medical or legal classifier.
 if(consent) return 'PASS'; // bodily use only; no other rights assessed
 if(emergency==='UNKNOWN')return 'UNKNOWN';
 if(emergency==='PASS'&&!alternative)return 'PASS'; // stipulated exception
 if(status===0||entitlement===0)return 'BLOCK';
 return entitlement===1?'PASS':'UNKNOWN';
};
let profiles=0,ambiguous=0,unanimousPass=0,unanimousBlock=0;
for(let n=1;n<=5;n++)for(let k=0;k<3**n;k++){
 let a=Array.from({length:n},(_,i)=>labels[Math.floor(k/3**i)%3]);let v=robust(a);
 ok(v==='PASS'===a.every(x=>x==='PASS'));ok(v==='BLOCK'===a.every(x=>x==='BLOCK'));
 ok(v===robust([...a].reverse()));ok(v===robust([...a,a[0]]));
 for(let l of labels){let w=robust([...a,l]);ok(v==='UNKNOWN'?w==='UNKNOWN':w===v||w==='UNKNOWN');}
 profiles++;if(v==='UNKNOWN')ambiguous++;else if(v==='PASS')unanimousPass++;else unanimousBlock++;
}
let bodyCases=0;
for(let s of [0,1])for(let e of [0,1,2])for(let c of [false,true])for(let h of labels)for(let a of [false,true]){
 let v=gate(s,e,c,h,a);ok(labels.includes(v));
 if(c)ok(v==='PASS');
 if(!c&&h==='BLOCK'&&e===0)ok(v==='BLOCK');
 if(!c&&h==='BLOCK'&&s===0)ok(v==='BLOCK');
 bodyCases++;
}
const dom=(a,b)=>a.every((x,i)=>x<=b[i])&&a.some((x,i)=>x<b[i]);
let vectorPairs=0,incomparable=0;const vs=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]);
for(let a of vs)for(let b of vs){ok(!(dom(a,b)&&dom(b,a)));ok(dom(a,b)===dom([...a].reverse(),[...b].reverse()));if(!dom(a,b)&&!dom(b,a)&&a.some((x,i)=>x!==b[i]))incomparable++;vectorPairs++;}
return {profiles,ambiguous,unanimousPass,unanimousBlock,bodyCases,vectorPairs,incomparable,checks};
}
console.log(JSON.stringify(audit(),null,2));
