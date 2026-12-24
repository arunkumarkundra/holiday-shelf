// Eight ragas, one for each watch of the day. Phrases are written by hand from published guides; the program chooses, times and plays them.
// Notes: S r R g G m M P d D n N.  low octave: N.   high octave: S'
// after a note:  - hold a little (each one adds time)   ~ slow swing on the note   / long slide into the next    (x) before a note: a touch of x first
(function(root){
const SR=22050,TAU=Math.PI*2,RAT={S:1,r:16/15,R:9/8,g:6/5,G:5/4,m:4/3,M:45/32,P:3/2,d:8/5,D:5/3,n:16/9,N:15/8},ORD='SrRgGmMPdDnN';
const RAGAS=[
{id:'lalit',h:3,name:'Lalit',dv:'ललित',notes:'SrGmMdN',vadi:'m',drone:'m',noUp:'',
 low:["N. r/S---","N. r G m---","d. N. r S---","N. r G- r S---"],
 mid:["N. r G m-- M m/G---","m M m G-- M G/r S---","G m M m/G---","G M d-- M m---"],
 high:["M d N S'---","M d N- S' r' S'---","N r' N d-- M d M m---","G M d N d-- M m--- G--"],
 end:["S' N d-- M d M m-- G---","M d M m-- G M G/r S----","m M m/G-- r S----"],show:["N. r G m---","m M m/G---","M d N S'---"]},
{id:'bhairav',h:6,name:'Bhairav',dv:'भैरव',notes:'SrGmPdN',vadi:'d',drone:'P',noUp:'',
 low:["S- (G)r~~~ S---","S N. (N.)d.~~ N. S---","(N.)d.~~~ N. S (G)r~~ S---","N. S G m/r~~~ S---"],
 mid:["S G m-- P---","G m (N)d~~~ P---","G m P- G m/r~~~ S---","G m (N)d~~ P- m G m/r~~~ S---"],
 high:["m P (N)d~~ N S'----","(N)d N S' (G')r'~~ S'---","S' N (N)d~~~ P---","G m (N)d~~ (N)d~~~ P---"],
 end:["P m G- m/r~~~~ S----","G m (N)d~~ P-- G m/r~~~~ S-----"],show:["G m (N)d~~~ P---","G m/r~~~ S---","m P (N)d~~ N S'---"]},
{id:'todi',h:9,name:'Miyan ki Todi',dv:'मियाँ की तोड़ी',notes:'SrgMPdN',vadi:'d',drone:'P',noUp:'',
 low:["d. N. S- r/g-- r S---","N. S r/g-- r g r S---","S r/g--- r/S---","S N. d.-- N. S---"],
 mid:["S r g- M/g-- r g r S---","r g M P---","M P d-- P---","M d P- M/g-- r g r S---","g M d---- P---"],
 high:["M d N S'---","d N S' r'/g'-- r' S'---","S' N d--- P---","N d-- M/g-- r g r S---"],
 end:["S' N d-- P- M/g--- r g r S----","M P d- M/g--- r/S-----"],show:["d. N. S r/g--- r S---","M P d--- M/g--","r g r S---"]},
{id:'sarang',h:12,name:'Brindavani Sarang',dv:'वृंदावनी सारंग',notes:'SRmPnN',vadi:'R',drone:'P',noUp:'n',
 low:["N. S R--- S--","S N. S R- m/R--- S--","P. N. S R-- N. S---","n. P. N. S---"],
 mid:["R m P-- m/R---","S R m P---","m P n P- m/R-- N. S---","R m P n/P- m/R---","S R m/R- P m/R---"],
 high:["m P N S'---","P N S' R'--- S'---","R' N S' n/P---","m P N S' R' N S'---"],
 end:["S' n/P-- m/R--- N. S----","P m/R-- m/R N. S-----"],show:["N. S R m/R--- ","m P n/P- m/R---","m P N S'---"]},
{id:'bhimpalasi',h:15,name:'Bhimpalasi',dv:'भीमपलासी',notes:'SRgmPDn',vadi:'m',drone:'P',noUp:'RD',
 low:["n. S---","P. n. S (m)g-- R S---","n. S m--- (m)g-- R S---","n. S (m)g- R S---"],
 mid:["n. S g m---","S g m-- P m/g-- m g R S---","g m P---","g m P n- D P---","m P/g-- m/g-- R S---"],
 high:["P n S'----","g m P n S'---","P n S' (m')g'-- R' S'---","S' n D P--- m---"],
 end:["S' n D P-- m P/g-- m g/R S----","P m/g--- m g/R S-----"],show:["n. S m---","g m P n- D P---","m P/g-- m g R S---"]},
{id:'yaman',h:18,name:'Yaman',dv:'यमन',notes:'SRGMPDN',vadi:'G',drone:'P',noUp:'',
 low:["N. R/G--- R- S---","N. D. N. R S---","D. N. R/G---","N. R/G-- R G N. R S----"],
 mid:["N. R G M/G---","G M P---","P M/G-- R G-- N. R S---","N. R G M D- P---","G M P- M/G-- R---"],
 high:["M D N---","G M D N S'----","N R'/G'-- R' S'---","S' N D- P--- M/G---"],
 end:["N D P M/G--- R- N. R S----","P M/G-- R- N. R S-----"],show:["N. R/G---","P M/G-- R N. R S---","M D N S'---"]},
{id:'bageshri',h:21,name:'Bageshri',dv:'बागेश्री',notes:'SRgmPDn',vadi:'m',drone:'m',noUp:'RP*',
 low:["S n. D.-- n. S---","D. n. S m----","S m-- (m)g-- R S---","n. D. n. S---"],
 mid:["S g m---","g m D-- n D-- m---","m P D- m/g-- R S---","S m-- D m--- g--"],
 high:["g m D n S'----","D n S' (m')g'-- R' S'---","S' n/D--- m---","m D n- D S'---"],
 end:["S' n D-- m P D- m/g--- R S----","n/D-- m-- (m)g--- R S-----"],show:["D. n. S m---","m D n/D-- m---","m P D- m/g-- R S---"]},
{id:'malkauns',h:0,name:'Malkauns',dv:'मालकौंस',notes:'Sgmdn',vadi:'m',drone:'m',noUp:'',
 low:["S n. d.--- n. S----","d. n. S g m----","g m- g/S----","m. d. n. S---"],
 mid:["S g m---- g/S---","g m d--- m----","m g m d n-- d m----","g m n/d-- m---"],
 high:["d n S'----","g m d n S'----","S' g'-- S' n/d---- m---","S' m'-- g'/S'---"],
 end:["S' n/d--- m-- g m/g- S-----","n d m-- g m/g/S------"],show:["g m d m/g m g S---","d. n. S g m---","m d n S'---"]}];
function parse(s){const out=[];for(const tk of s.trim().split(/\s+/)){const re=/(\(([SrRgGmMPdDnN])([.']?)\))?([SrRgGmMPdDnN])([.']?)([-~]*)(\/?)/g;let m;while((m=re.exec(tk))&&m[0]){const o=c=>c==='.'?-1:c==="'"?1:0;out.push({n:m[4],o:o(m[5]),hold:(m[6].match(/-/g)||[]).length,sw:(m[6].match(/~/g)||[]).length,slide:!!m[7],kan:m[2]?{n:m[2],o:o(m[3])}:null})}}return out}
const lg=x=>Math.log2(RAT[x.n])+x.o,step=x=>ORD.indexOf(x.n)+12*x.o;
const sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*x*(x*(6*x-15)+10)};
// a phrase becomes a timed list, then one continuous curve of pitch and loudness
function plan(s,rnd,pace=1){const a=parse(s);let t=0;const L=[];a.forEach((x,i)=>{const last=i===a.length-1;let d=.36+.1*rnd();if(x.hold)d=.34+.56*x.hold*(.9+.25*rnd());if(x.sw)d=.35+.62*x.sw*(.93+.15*rnd());if(last)d+=.35;d*=pace;L.push({...x,t,d,v:lg(x)});t+=d});return{L,len:t+.35}}
function curve(P){const{L}=P,tr=L.map((x,i)=>i?(L[i-1].slide?Math.min(.62,L[i-1].d*.62):Math.min(.17,L[i-1].d*.42)):0);
 return t=>{let i=L.length-1;while(i>0&&t<L[i].t)i--;const x=L[i],u=t-x.t;let v=x.v;if(i<L.length-1){const w=tr[i+1],s0=x.d-w;if(u>s0)v+=(L[i+1].v-x.v)*sm((u-s0)/w)}
 if(x.kan&&u<.2)v+=(lg(x.kan)-x.v)*(1-sm((u-.06)/.13));else if(i===0&&!x.kan&&u<.16)v-=.055*(1-sm(u/.15));
 if(x.sw){const rest=x.d-(i<L.length-1?tr[i+1]:0),e=sm((u-.28)/.35)*sm((rest-u)/.3);v+=.040*e*(Math.sin(TAU*1.55*(u-.28)))}
 else if(x.hold>1||i===L.length-1){const rest=x.d-(i<L.length-1?tr[i+1]:0),e=sm((u-.7)/.8)*sm((rest-u)/.25);v+=.0085*e*Math.sin(TAU*4.7*u)}return v}}
function loud(P){const{L,len}=P,e=L[L.length-1];return t=>{let a=sm(t/.13)*sm((len-.05-t)/.75);for(let i=1;i<L.length;i++){const x=L[i],q=(t-x.t)/.055,same=L[i-1].v===x.v;a*=1-(same?.75:.16)*Math.exp(-q*q)}let i=L.length-1;while(i>0&&t<L[i].t)i--;const u=(t-L[i].t)/L[i].d;a*=.80+.20*Math.sin(Math.PI*Math.min(1,u*1.1))*(L[i].hold>1?1:.5);return a}}
// a reed-flute voice
function flute(P,sa,rnd){const n=Math.ceil(P.len*SR),o=new Float32Array(n),pc=curve(P),am=loud(P);let ph=0,lp1=0,lp2=0,b1=0,b2=0,f=sa,a=0,df=0,da=0;const H=32;
 for(let i=0;i<n;i++){if(i%H===0){const t=(i+H)/SR,F=sa*Math.pow(2,pc(t)),A=am(t);if(i===0)f=sa*Math.pow(2,pc(0));df=(F-f)/H;da=(A-a)/H}f+=df;a+=da;ph+=f/SR;if(ph>=1)ph-=1;const w=rnd()*2-1,p=TAU*ph,br=a*a;
  const c=2*Math.cos(TAU*Math.min(.45,f*2/SR))*.985,y=w*.02+c*b1-.970*b2;b2=b1;b1=y;lp1+=.55*(w-lp1);lp2+=.12*(lp1-lp2);
  const reg=Math.max(0,Math.min(1,(f/sa-.6)/1.6));
  o[i]=a*(.62*Math.sin(p)+(.30-.12*reg)*Math.sin(2*p+.4)+(.17-.10*reg)*br*Math.sin(3*p+1.1)+.075*(1-reg)*br*Math.sin(4*p+.7)+.03*br*(1-reg)*Math.sin(5*p))+a*(.055*y+.045*(lp1-lp2)*(.6+.4*Math.sin(p)))}return o}
// one plucked tanpura string: a bright buzz that slides down through the harmonics
function string(f,len,rnd,seed=0){const n=Math.ceil(len*SR),o=new Float32Array(n),K=Math.min(46,Math.floor(9000/f));for(let k=1;k<=K;k++){const w=TAU*f*k*(1+.000035*k*k)/SR,c=2*Math.cos(w);let s1=Math.sin(-w+k*k*.9+seed),s2=Math.sin(-2*w+k*k*.9+seed);const T=2.9/(1+.03*k),base=.95/Math.pow(k,.85);for(let i=0;i<n;i++){const s=c*s1-s2;s2=s1;s1=s;if(i%64===0){const t=i/SR,ctr=5+26*Math.exp(-t/.75)*sm(t/.05+.35),g=Math.exp(-Math.pow((k-ctr)/(3.2+ctr*.30),2));o._a=base*(.34+2.1*g*Math.sqrt(k)*.42)*Math.exp(-t/T)}o[i]+=o._a*s}}
 for(let i=0;i<n;i++)o[i]*=sm(i/SR/.012)*sm((n-i)/SR/.4);let m=0;for(const v of o)m=Math.max(m,Math.abs(v));for(let i=0;i<n;i++)o[i]/=m;return o}
// the order of an alap: begin around Sa, open upwards, touch the high Sa, come home
function* alap(R,rnd){const bag={},pick=z=>{if(!bag[z]||!bag[z].length)bag[z]=R[z].slice().sort(()=>rnd()-.5);return bag[z].pop()};for(let round=0;;round++){const pl=round===0?['low','low','low','mid','low','mid','mid','mid','high','mid','high','high','end']:['low','mid','low','mid','mid','high','mid','high','high','high','end'];for(const z of pl){const s=pick(z);yield{s,z,gap:(z==='end'?3.4:1.0)+rnd()*1.1}}}}
const api={SR,RAT,ORD,RAGAS,parse,plan,curve,loud,flute,string,alap,lg,step};if(typeof module!=='undefined')module.exports=api;else root.Raga=api})(this);
