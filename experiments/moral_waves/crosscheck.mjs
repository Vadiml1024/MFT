// Independent path-graph spectral check; node crosscheck.mjs
import fs from 'node:fs';
const a=JSON.parse(fs.readFileSync(new URL('./results.json',import.meta.url)));
let err=0;
for(const row of a.rows)for(let i=0;i<5;i++){let w=0,d=0;for(let j=0;j<5;j++){const lam=2-2*Math.cos(Math.PI*j/5),phi=i=>j===0?1/Math.sqrt(5):Math.sqrt(2/5)*Math.cos(Math.PI*j*(i+.5)/5),o=Math.sqrt(.5+lam-.16);w+=phi(i)*phi(0)*Math.exp(-.4*row.t)*(Math.cos(o*row.t)+.4/o*Math.sin(o*row.t));d+=phi(i)*phi(0)*Math.exp(-(.8*lam+.5)*row.t)}err=Math.max(err,Math.abs(w-row.wave[i]),Math.abs(d-row.diffusion[i]))}
console.log(err);if(err>1e-8)throw Error('spectral mismatch');