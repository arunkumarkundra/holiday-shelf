const T=require('../../banyan-halt/sim.js');const{P}=T;const kinds=Object.keys(T.T);const seeds=+process.argv[2]||1,verbose=process.argv[3]!=='q';
const stats={};let t0=Date.now();
for(let sd=1;sd<=seeds;sd++){let s=T.start(sd*7919);const subj=Object.keys(P).filter(k=>!P[k].kid);
 for(let i=0;i<kinds.length;i++){const k=kinds[(i+sd)%kinds.length];const w=['sugar','film','wish'].includes(k)?null:subj[(sd*5+i*7)%subj.length];const q=k==='like'?(sd%2?'ibrahim':subj[(sd*3+i)%subj.length]):null;const ww=k==='like'&&sd%2?'shetty':w;if(q===ww&&q)continue;let to;do to=Object.keys(P)[(sd*11+i*5+Math.random()*29|0)%29];while(to===ww||to===q);
  T.whisper(s,to,{k,w:ww,q});if(verbose)console.log(`\n=== ${T.DAYS[s.day%7]} ${s.t/60|0}:${s.t%60} | you tell ${P[to].s}: ${T.say(s.r.f)}`);let n=0,beats=0,g=0;
  while(g++<4000){for(const e of T.step(s)){beats++;const tm=`${String(s.t/60|0).padStart(2,0)}:${String(s.t%60).padStart(2,0)} ${e.at}`;if(e.k!=='board'&&s.r.stage<2)n=T.knows(s).length;if(verbose)console.log(e.k==='board'?`   BOARD: ${e.lines.join(' / ')}`:e.line&&e.a?`  ${tm} [${P[e.a].s}] ${e.line}  [${e.b?P[e.b].s:''}] ${e.re||''}`:`  ${tm} * ${e.line}`)}if(s.r.stage===3)break}
  (stats[k]=stats[k]||[]).push([s.r.n??n,beats,n,g])}}
for(const k in stats){const a=stats[k],m=j=>(a.reduce((x,y)=>x+y[j],0)/a.length).toFixed(1);console.log(k,'crowd',m(0),'min',Math.min(...a.map(x=>x[0])),'max',Math.max(...a.map(x=>x[0])),'beats',m(1),'max',Math.max(...a.map(x=>x[1])),'know',m(2))}
console.log('ms',Date.now()-t0);
