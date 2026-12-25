// Invents the cases, and keeps only fair ones: with everybody in a room of their own there is exactly one arrangement in which
// exactly one statement is false, and none in which all are true. node make.js   writes the-last-laddoo/cases.js
const fs=require('fs'),R=require('../../the-last-laddoo/rules.js');let s=20261226;const rnd=()=>(s=s*16807%2147483647)/2147483647,pick=a=>a[rnd()*a.length|0],shuf=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=rnd()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
// kinds by level: weight of each
const W={1:{in:3,down:1,notin:1,next:2,pin:1},2:{in:2,up:1,down:1,next:2,above:2,below:2,pin:1,floor:1},3:{in:.8,up:.7,down:.7,next:3,above:2.4,below:2.4,pin:1,floor:1.2,nofloor:1,end:1,mid:.8,notin:.4},4:{in:.25,up:.6,down:.6,next:3,above:2.5,below:2.5,pin:.7,floor:1.4,nofloor:1.2,end:1,mid:1,notin:.5,left:1.2,right:1.2,btw:1.2}};
function say(lv,me,at,c,f,n,truth,no){const w=W[lv],K=Object.keys(w);for(let t=0;t<400;t++){let r=rnd()*K.reduce((a,k)=>a+w[k],0),k=K[0];for(const q of K){r-=w[q];if(r<0){k=q;break}}
  if(f===1&&['up','down','above','below','floor','nofloor'].includes(k))continue;if(c<3&&['end','mid','btw'].includes(k))continue;if(no.has(k))continue;
  const o=()=>{let p;do p=rnd()*n|0;while(p===me);return p};let S;if(k==='in'||k==='notin')S=[k,truth===(k==='in')?at[me]:rnd()*f*c|0];else if(k==='pin')S=[k,o(),rnd()*f*c|0];else if(k==='btw'){const a=o();let b;do b=o();while(b===a);S=[k,Math.min(a,b),Math.max(a,b)]}else if(['up','down','end','mid'].includes(k))S=[k];else S=[k,o()];
  if(k==='pin'&&truth)S[2]=at[S[1]];if(R.told(S,me,at,c)===truth)return S}return null}
function make(lv,f,c,n,maxIn){for(let t=0;t<40000;t++){const at=shuf([...Array(f*c).keys()]).slice(0,n),liar=rnd()*n|0,L=[];let dir=0,bad=false;const cnt={};for(let i=0;i<n;i++){const no=new Set;if(dir>=maxIn){no.add('in');no.add('pin')}for(const k in cnt)if(cnt[k]>=(lv<3?2:3))no.add(k);const S=say(lv,i,at,c,f,n,i!==liar,no);if(!S){bad=true;break}if(S[0]==='in'||S[0]==='pin')dir++;cnt[S[0]]=(cnt[S[0]]||0)+1;L.push(S)}
  if(bad)continue;if(R.count(L,f*c,c,0,1).length)continue;const one=R.count(L,f*c,c,1,2);if(one.length!==1)continue;
  // nobody left out of everything, and each statement has to matter
  const seen=new Set(L.flatMap(R.who));if(lv>2&&L.some((S,i)=>S[0]==='notin'&&!seen.has(i)))continue;
  const two=R.count(L,f*c,c,2,400).length;return{lv,f,c,n,at,liar,L,two,hard:Math.log2(1+two)+(n-3)*.9-dir*.9}}return null}
const CAST=8,code=q=>{const p=shuf([...Array(CAST).keys()]).slice(0,q.n);return[q.f,q.c,p,q.at,q.L.map(S=>S.map(x=>x))]};
const set=(k,lv,f,c,n,m)=>Array.from({length:k},()=>make(lv,f,c,n,m)).filter(Boolean).sort((a,b)=>a.hard-b.hard);
const A=[...set(3,1,1,3,3,3).slice(0,2),...set(16,2,2,2,4,2).filter((_,i)=>i%4===0),...set(24,3,2,3,5,2).filter((_,i)=>i%4===0),...set(36,3,2,3,6,2).filter((_,i)=>i%4===1),...set(24,4,2,3,6,1).filter((_,i)=>i%4===2),...set(18,4,2,4,7,1).filter((_,i)=>i%3===1),...set(21,4,2,4,8,1).filter((_,i)=>i%3===2)];
const days=[];const kinds=[[3,2,3,5,2],[3,2,3,6,2],[4,2,3,6,1],[3,2,3,6,1],[4,2,3,6,1],[4,2,4,7,1],[4,2,4,8,1]];for(let i=0;i<371;i++)days.push(make(...kinds[i%7]));
console.log('ladder',A.length,A.map(q=>`${q.f}x${q.c}/${q.n}:${q.hard.toFixed(1)}`).join(' '));console.log('days',days.filter(Boolean).length,'of',days.length);
fs.writeFileSync(__dirname+'/../../the-last-laddoo/cases.js','// made by workshop/the-last-laddoo/make.js: [floors, rooms on a floor, who, where they really were, what they said]\nconst CASES='+JSON.stringify(A.map(code))+',DAYS='+JSON.stringify(days.filter(Boolean).map(code))+';\n');
const kc={};for(const q of A.concat(days).filter(Boolean))for(const S of q.L)kc[S[0]]=(kc[S[0]]||0)+1;console.log(kc);const li={};for(const q of days.filter(Boolean))li[q.liar]=(li[q.liar]||0)+1;console.log('liar position',li);
