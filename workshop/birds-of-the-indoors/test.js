const {SR,V,sono}=require('./page/voices.js'),fs=require('fs');fs.mkdirSync('wav',{recursive:true});const S={};
for(const k in V){const t=Date.now(),x=V[k](),d=Date.now()-t;let m=0,e=0,bad=0,dc=0;for(const v of x){m=Math.max(m,Math.abs(v));e+=v*v;dc+=v;if(!isFinite(v))bad++}console.log(k.padEnd(9),(x.length/SR).toFixed(1)+'s','peak',m.toFixed(2),'rms',Math.sqrt(e/x.length).toFixed(3),'dc',(dc/x.length).toFixed(4),'bad',bad,d+'ms');S[k]=sono(x).map(c=>[...c].map(v=>+v.toFixed(2)))}
fs.writeFileSync('sono.json',JSON.stringify(S));
