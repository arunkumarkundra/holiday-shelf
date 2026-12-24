// Answer Back: rules and a small player. Squares 0..35, row by row. 1 = black (top to bottom), 2 = white (left to right).
(function(root){
const N=36,DX=[0,1,0,-1,1,1,-1,-1],DY=[-1,0,1,0,-1,1,1,-1],NB=[],LINE=[];
for(let i=0;i<N;i++){const x=i%6,y=i/6|0;NB.push(DX.map((d,k)=>{const a=x+d,b=y+DY[k];return a<0||b<0||a>5||b>5?-1:b*6+a}))}
for(let i=0;i<N;i++){const o=[];for(let d=0;d<8;d++)for(let q=NB[i][d];q>=0;q=NB[q][d])o.push(q);LINE.push(o)}
const start=()=>({b:new Int8Array(N),last:-1,t:1,ply:0,win:0});
const copy=s=>({b:s.b.slice(),last:s.last,t:s.t,ply:s.ply,win:s.win});
function legal(s){if(s.win)return[];const o=[];if(s.last>=0){for(const q of LINE[s.last])if(!s.b[q])o.push(q);if(o.length)return o}for(let i=0;i<N;i++)if(!s.b[i])o.push(i);return o}
function flips(s,i){const me=s.t,op=3-me,o=[];for(let d=0;d<8;d++){let q=NB[i][d],k=0;while(q>=0&&s.b[q]===op){q=NB[q][d];k++}if(k&&q>=0&&s.b[q]===me){q=NB[i][d];while(k--){o.push(q);q=NB[q][d]}}}return o}
const mk=new Int32Array(N),st=new Int32Array(N);let stamp=0;
function joined(b,p){stamp++;let n=0;for(let k=0;k<6;k++){const i=p===1?k:k*6;if(b[i]===p){mk[i]=stamp;st[n++]=i}}while(n){const q=st[--n];if(p===1?q>29:q%6===5)return true;for(let d=0;d<4;d++){const r=NB[q][d];if(r>=0&&mk[r]!==stamp&&b[r]===p){mk[r]=stamp;st[n++]=r}}}return false}
function play(s,i){const f=flips(s,i),me=s.t;s.b[i]=me;for(const q of f)s.b[q]=me;s.last=i;s.ply++;s.t=3-me;if(joined(s.b,me))s.win=me;else if(s.ply===N)s.win=3;return f}
// shortest winning chain, to show at the end
function chain(b,p){const from=new Int32Array(N).fill(-2),q=[];for(let k=0;k<6;k++){const i=p===1?k:k*6;if(b[i]===p){from[i]=-1;q.push(i)}}for(let h=0;h<q.length;h++){const c=q[h];if(p===1?c>29:c%6===5){const o=[];for(let x=c;x>=0;x=from[x])o.push(x);return o}for(let d=0;d<4;d++){const r=NB[c][d];if(r>=0&&from[r]===-2&&b[r]===p){from[r]=c;q.push(r)}}}return[]}
function think(root,sims,ms,rnd=Math.random){const t0=Date.now(),R={m:-1,p:3-root.t,n:0,w:0,c:null};let k=0;for(;k<sims;k++){if(ms&&(k&63)===63&&Date.now()-t0>ms)break;const s=copy(root),path=[R];let x=R;
 while(!s.win){if(!x.c){if(x.n<2&&x!==R)break;const L=legal(s);for(let i=L.length-1;i>0;i--){const j=rnd()*(i+1)|0;[L[i],L[j]]=[L[j],L[i]]}x.c=L.map(m=>({m,p:s.t,n:0,w:0,c:null}))}const lg=Math.log(x.n+1);let b=null,bv=-1;for(const c of x.c){const v=c.n?c.w/c.n+Math.sqrt(lg/c.n):10+rnd();if(v>bv){bv=v;b=c}}x=b;play(s,x.m);path.push(x);if(!x.n)break}
 while(!s.win){const L=legal(s);play(s,L[rnd()*L.length|0])}for(const q of path){q.n++;q.w+=s.win===3?.5:s.win===q.p?1:0}}
 let b=R.c[0];for(const c of R.c)if(c.n>b.n)b=c;return{m:b.m,v:b.w/b.n,sims:k}}
const api={N,NB,LINE,start,copy,legal,flips,play,joined,chain,think};if(typeof module!=='undefined')module.exports=api;else root.Game=api})(typeof self!=='undefined'?self:this);
