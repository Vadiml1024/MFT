// MFT-002: deterministic synthetic model comparison. Node.js, no packages.
function experiment(){
  const models=[
    ["H","Hyperbolic","#a75d21",x=>1/(1+x)],
    ["L","Lorentzian (MFT)","#145c91",x=>1/(1+x*x)],
    ["E","Exponential","#258363",x=>Math.exp(-Math.LN2*x)],
    ["G","Gaussian","#8657a4",x=>Math.exp(-Math.LN2*x*x)]
  ];
  const distances=[0,.1,.25,.5,1,2,3,4,5,10];
  const check=(v,m)=>{if(!v)throw Error(m)};
  let checks=0;
  for(const [id,, ,f] of models){
    check(f(0)===1 && Math.abs(f(1)-.5)<1e-14,id+" anchors");checks++;
    for(let i=0;i<1000;i++){const x=i/100,y=(i+1)/100;check(f(x)>0&&f(x)<=1&&f(x)>=f(y),id+" range/monotonic");}checks++;
  }
  const csv=["x,H,L,E,G",...distances.map(x=>[x,...models.map(m=>m[3](x).toExponential(10))].join(","))].join("\n")+"\n";
  const table="| x | H | L | E | G |\n|---:|---:|---:|---:|---:|\n"+distances.map(x=>"| "+[x,...models.map(m=>{const y=m[3](x);return y<1e-5?y.toExponential(3):y.toFixed(5)})].join(" | ")+" |").join("\n");
  const X=x=>85+130*x,Y=y=>365-290*y;
  const paths=models.map(([id,label,color,f])=>`<polyline fill="none" stroke="${color}" stroke-width="${id==="L"?3.5:2.5}" stroke-linejoin="round" points="${Array.from({length:251},(_,i)=>{const x=i/50;return X(x).toFixed(2)+","+Y(f(x)).toFixed(2)}).join(" ")}"/>`).join("\n");
  const ticks=Array.from({length:6},(_,i)=>`<line x1="${X(i)}" y1="75" x2="${X(i)}" y2="365" stroke="#e0e5e9"/><text x="${X(i)}" y="387" text-anchor="middle">${i}</text>`).join("\n")+Array.from({length:5},(_,i)=>{const y=i/4;return `<line x1="85" y1="${Y(y)}" x2="735" y2="${Y(y)}" stroke="#e0e5e9"/><text x="73" y="${Y(y)+4}" text-anchor="end">${y.toFixed(2)}</text>`}).join("\n");
  const legend=models.map(([id,label,color],i)=>`<line x1="${85+i*180}" y1="434" x2="${110+i*180}" y2="434" stroke="${color}" stroke-width="3"/><text x="${117+i*180}" y="438" font-size="12">${label}</text>`).join("\n");
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="850" height="475" viewBox="0 0 850 475" role="img" aria-label="Four model curves matched at half-weight distance one"><rect width="850" height="475" fill="#ffffff"/><g font-family="Arial,sans-serif" fill="#24333f" font-size="13"><text x="85" y="31" font-size="22" font-weight="bold">MFT-002 | Competing attenuation kernels</text><text x="85" y="53" font-size="13">Analytic curves, not observations · all models have w(1) = 0.5</text>${ticks}<line x1="85" y1="365" x2="735" y2="365" stroke="#24333f"/><line x1="85" y1="75" x2="85" y2="365" stroke="#24333f"/><text x="410" y="409" text-anchor="middle">Distance / half-weight radius</text><text x="22" y="220" transform="rotate(-90 22 220)" text-anchor="middle">Relative weight</text>${paths}<circle cx="${X(1)}" cy="${Y(.5)}" r="4" fill="#24333f"/>${legend}<text x="85" y="461" font-size="11">Deterministic computation; no participants, no fitted coefficients.</text></g></svg>\n`;
  return {csv,svg,table,checks};
}
import { writeFileSync } from 'node:fs';
const result = experiment();
writeFileSync(new URL('./comparison.csv', import.meta.url), result.csv);
writeFileSync(new URL('./comparison.svg', import.meta.url), result.svg);
console.log(result.table);
console.log('PASS:', result.checks, 'check groups');
