function makeNumerics(){
  const C=[0,10,30,50,70,90,110,130,150,170,190], LOGN=.5*Math.log(2*Math.PI);
  const sp=x=>Math.max(0,x)+Math.log1p(Math.exp(-Math.abs(x)));
  const sig=x=>x>=0?1/(1+Math.exp(-x)):Math.exp(x)/(1+Math.exp(x));
  function bounds(c){if(!C.includes(c))throw Error("category");return c===0?[-Infinity,0]:c===190?[1.8,Infinity]:[(c-10)/100,(c+10)/100]}
  function validate(c,mu,s,tau){if(c.length<1||c.length>7||c.length!==mu.length||!c.every(x=>C.includes(x))||!mu.every(x=>Number.isFinite(x)&&Math.abs(x)<=30)||!(s>=.019&&s<=4.01)||!Number.isFinite(tau)||Math.abs(tau)>2.01)throw Error("outside numerical test domain");}
  function lp(c,m,s){let [l,u]=bounds(c),a=(l-m)/s,b=(u-m)/s;return c===0?-sp(-b):c===190?-sp(a):-sp(-b)-sp(a)+Math.log(-Math.expm1(-.2/s));}
  function score(c,m,s){let [l,u]=bounds(c),a=(l-m)/s,b=(u-m)/s;return c===0?-sig(-b)/s:c===190?sig(a)/s:(sig(a)-sig(-b))/s;}
  function joint(c,mu,s,tau,tol=1e-10){
    validate(c,mu,s,tau);
    if(tau===0)return {logp:c.reduce((v,k,i)=>v+lp(k,mu[i],s),0),tail:0,error:0,evaluations:0};
    const logf=z=>c.reduce((v,k,i)=>v+lp(k,mu[i]+tau*z,s),-z*z/2-LOGN);
    const slope=z=>c.reduce((v,k,i)=>v+tau*score(k,mu[i]+tau*z,s),-z);
    let a=-c.length*Math.abs(tau)/s-1,b=-a;
    if(!(slope(a)>0&&slope(b)<0))throw Error("mode not bracketed");
    for(let i=0;i<80;i++){let m=(a+b)/2;if(slope(m)>0)a=m;else b=m;}
    let m=(a+b)/2,peak=logf(m),lo=m-12,hi=m+12,evals=0,error=0;
    function f(x){evals++;return Math.exp(logf(x)-peak);}
    function sim(a,b,fa,fm,fb,S,eps,depth){let m=(a+b)/2,l=(a+m)/2,r=(m+b)/2,fl=f(l),fr=f(r),L=(m-a)*(fa+4*fl+fm)/6,R=(b-m)*(fm+4*fr+fb)/6,d=L+R-S;
      if(Math.abs(d)<=15*eps){error+=Math.abs(d)/15;return L+R+d/15;}
      if(depth===0||evals>250000)throw Error("integration budget exceeded");
      return sim(a,m,fa,fl,fm,L,eps/2,depth-1)+sim(m,b,fm,fr,fb,R,eps/2,depth-1);
    }
    let val=0;
    for(let j=0;j<24;j++){let a=lo+j,b=a+1,fa=f(a),fb=f(b),fm=f((a+b)/2),S=(fa+4*fm+fb)/6;val+=sim(a,b,fa,fm,fb,S,tol/24,24);}
    let dl=slope(lo),dr=slope(hi);
    if(!(dl>0&&dr<0&&val>0&&Number.isFinite(val)))throw Error("invalid tail or integral");
    const tail=(Math.exp(logf(lo)-peak)/dl+Math.exp(logf(hi)-peak)/(-dr))/val;
    if(!(tail<1e-12&&error/val<1e-7))throw Error("error gate");
    return {logp:peak+Math.log(val),tail,error:error/val,evaluations:evals};
  }
  // Separate algebra, mode search, and fixed composite Gauss-Legendre rule.
  const X=[.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363], W=[.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763];
  function refParts(k,m,s){
    let [l,u]=bounds(k),a=(l-m)/s,b=(u-m)/s;
    if(k===0)return [-sp(-b),-sig(-b)/s,-b*sig(-b)];
    if(k===190)return [-sp(a),sig(a)/s,a*sig(a)];
    let g=.2/s;return [a+Math.log(Math.expm1(g))-sp(a)-sp(b),(sig(a)+sig(b)-1)/s,a*sig(a)-b*sig(-b)-g/Math.expm1(g)];
  }
  function reference(c,mu,s,tau,h=.0625,grad=false){
    validate(c,mu,s,tau);
    function lf(z){let v=-z*z/2-LOGN;for(let i=0;i<c.length;i++)v+=refParts(c[i],mu[i]+tau*z,s)[0];return v;}
    let a=-c.length*Math.abs(tau)/s-1,b=-a;
    for(let i=0;i<100;i++){let l=(2*a+b)/3,r=(a+2*b)/3;if(lf(l)<lf(r))a=l;else b=r;}
    let m=(a+b)/2,p=lf(m),n=Math.ceil(24/h),sum=0,g=Array(c.length+2).fill(0);
    for(let j=0;j<n;j++){let mid=m-12+(j+.5)*24/n,half=12/n;
      for(let k=0;k<4;k++)for(let sign of [-1,1]){
        let z=mid+sign*half*X[k],v=-z*z/2-LOGN,sc=[];
        for(let i=0;i<c.length;i++){let q=refParts(c[i],mu[i]+tau*z,s);v+=q[0];if(grad)sc.push(q);}
        let w=half*W[k]*Math.exp(v-p);sum+=w;
        if(grad){for(let i=0;i<c.length;i++){g[i]+=w*sc[i][1];g[c.length]+=w*sc[i][2];g[c.length+1]+=w*z*sc[i][1];}}
      }
    }
    if(!(sum>0&&Number.isFinite(sum)))throw Error("reference integral");
    return {logp:p+Math.log(sum),gradient:grad?g.map(x=>x/sum):null};
  }
  function fd(c,mu,s,tau){
    const pars=[...mu,Math.log(s),tau], out=[];
    const fun=p=>joint(c,p.slice(0,c.length),Math.exp(p[c.length]),p[c.length+1],1e-12).logp;
    for(let j=0;j<pars.length;j++){let h=1e-5*Math.max(1,Math.abs(pars[j])),p=pars.slice();p[j]+=2*h;let a=fun(p);p[j]-=h;let b=fun(p);p[j]-=2*h;let d=fun(p);p[j]-=h;let e=fun(p);out.push((-a+8*b-8*d+e)/(12*h));}
    return out;
  }
  return {C,lp,joint,reference,fd};
}

function experiment(){
  const {C,lp,joint,reference,fd}=makeNumerics();
  const rows=[],norm=[],failures=[], maxima={joint_reference:0,reference_refinement:0,candidate_refinement:0,tail_bound:0,estimated_relative_error:0,nesting:0,gradient:0,normalization:0,permutation:0},counts={cases:0,gradient_components:0,nesting:0,normalization:0,permutation:0,invalid_input:0};
  function check(k,x,lim,where){if(!Number.isFinite(x)||x>lim)failures.push({check:k,value:Number.isFinite(x)?x:String(x),limit:lim,where});if(Number.isFinite(x))maxima[k]=Math.max(maxima[k]||0,x);}
  for(let n=1;n<=7;n++)for(let pattern=0;pattern<4;pattern++)for(let s of [.02,.1,4])for(let tau of [0,.1,1,2]){
    let c=Array.from({length:n},(_,i)=>pattern===0?0:pattern===1?190:pattern===2?[0,190,10,170,90,30,150][i]:[10,30,50,70,90,110,130][i]);
    let mu=Array.from({length:n},(_,i)=>pattern===0?13-i:pattern===1?-13+i:pattern===2?(i%2===0?8:-8):1.8-i*.3);
    let id={n,pattern,s,tau};counts.cases++;
    try{
      let a=joint(c,mu,s,tau),b=joint(c,mu,s,tau,1e-12),grad=(n===1||n===4||n===7)&&[.02,4].includes(s),r=reference(c,mu,s,tau,.03125,false),q=reference(c,mu,s,tau,.015625,grad);
      let row={...id,c,mu,logp:b.logp,reference:q.logp,refinement:Math.abs(r.logp-q.logp),candidate_refinement:Math.abs(a.logp-b.logp),tail:b.tail,error:b.error,evaluations:b.evaluations};
      check("joint_reference",Math.abs(b.logp-q.logp),1e-7,id);check("reference_refinement",row.refinement,1e-7,id);check("candidate_refinement",row.candidate_refinement,1e-7,id);check("tail_bound",b.tail,1e-12,id);check("estimated_relative_error",b.error,1e-7,id);
      if(tau===0){counts.nesting++;row.nesting=Math.abs(b.logp-c.reduce((v,k,i)=>v+lp(k,mu[i],s),0));check("nesting",row.nesting,1e-12,id);}
      let perm=joint(c.slice().reverse(),mu.slice().reverse(),s,tau);row.permutation=Math.abs(a.logp-perm.logp);counts.permutation++;check("permutation",row.permutation,1e-7,id);
      if(grad){let g=fd(c,mu,s,tau);row.gradient_fd=g;row.gradient_reference=q.gradient;for(let j=0;j<g.length;j++){counts.gradient_components++;check("gradient",Math.abs(g[j]-q.gradient[j])/(1+Math.abs(q.gradient[j])),2e-6,{...id,component:j});}}
      rows.push(row);
    }catch(e){failures.push({check:"exception",where:id,message:String(e)});rows.push({...id,error:String(e)});}
  }
  for(let s of [.02,4])for(let tau of [0,2]){
    let total=0;for(let c of C)for(let d of C)total+=Math.exp(joint([c,d],[.8,1.8],s,tau).logp);
    norm.push({s,tau,tasks:2,total});counts.normalization++;check("normalization",Math.abs(total-1),1e-8,{s,tau,tasks:2});
    let c=[0,190,10,170,90,30],m=[.8,1.8,.4,1.2,.7,-.3],prefix=joint(c,m,s,tau).logp;
    let vals=C.map(k=>joint([...c,k],[...m,.5],s,tau).logp-prefix),ratio=vals.reduce((v,x)=>v+Math.exp(x),0);
    norm.push({s,tau,tasks:7,prefix_marginal_ratio:ratio});counts.normalization++;check("normalization",Math.abs(ratio-1),1e-8,{s,tau,tasks:7});
  }
  for(let p of [[[],[],1,1],[[1],[0],1,1],[[0],[0],0,1],[[0],[0],1,3],[[0],[NaN],1,1],[[0],[],1,1]]){try{joint(...p);failures.push({check:"invalid_input_accepted",input:String(p)});}catch{counts.invalid_input++;}}
  return {protocol:"joint-synthetic-r2-reference-refinement",base:"aa9d8af6c18703e61f3098d517bf7f468f2f0e6a",engine:typeof process==="undefined"?"ECMAScript V8 tool runtime (exact version not exposed); IEEE-754 binary64":process.version+"; V8 "+process.versions.v8+"; IEEE-754 binary64",seed:null,empirical_fits:0,counts,maxima,failures,normalization:norm,rows};
}

const result=experiment();
console.log(JSON.stringify(result,null,2));
if(result.failures.length) process.exitCode=1;
