// The line: when the train is where, how fast, what is outside, and what the sky is doing. t is seconds since you sat down; the night takes about twelve minutes.
(function(){'use strict';
const lerp=(a,b,t)=>a+(b-a)*t,clamp=(v,a,b)=>v<a?a:v>b?b:v,at=(K,t)=>{let i=1;while(i<K.length-1&&K[i][0]<t)i++;const a=K[i-1],b=K[i];return lerp(a[1],b[1],clamp((t-a[0])/(b[0]-a[0]||1),0,1))};
const END=730;
// speed, in metres a second (gentler than a real one, so that there is time to look)
const V=[[0,0],[40,0],[56,4.2],[98,5],[116,12.5],[158,12.5],[168,9],[202,9],[212,6],[230,4.6],[240,8],[247,4.6],[270,4.6],[280,10],[326,10],[334,13],[392,13],[404,0],[448,0],[464,11],[508,11],[520,0],[558,0],[574,12],[648,12],[684,7.5],[700,4.6],[714,0],[830,0]];
// the clock, in minutes after six in the evening
const h=(H,M)=>(H<12?H+6:H-18)*60+M;
const CLOCK=[[0,h(20,50)],[40,h(20,52)],[62,h(21,22)],[82,h(21,44)],[108,h(22,10)],[158,h(22,50)],[203,h(23,20)],[240,h(23,46)],[276,h(0,8)],[328,h(1,20)],[393,h(2,12)],[404,h(2,25)],[448,h(2,44)],[464,h(3,4)],[508,h(3,36)],[520,h(3,40)],[558,h(3,52)],[574,h(4,35)],[608,h(5,18)],[648,h(5,58)],[684,h(6,26)],[714,h(6,47)],[730,h(6,50)]];
const DT=.25,D=[0];for(let i=1;i<=(END+80)/DT;i++)D.push(D[i-1]+at(V,(i-.5)*DT)*DT);
const X=t=>{const u=clamp(t/DT,0,D.length-1.001),i=Math.floor(u);return lerp(D[i],D[i+1],u-i)},speed=t=>at(V,t),clock=t=>at(CLOCK,t);
// country, by the time at which the window passes it
const LAND=[[-40,'town'],[57,'edge'],[98,'field'],[160,'river'],[204,'field'],[213,'road'],[234,'edge'],[244,'town'],[274,'field'],[330,'field'],[392,'pond'],[454,'field'],[466,'ghat'],[512,'town'],[564,'field'],[648,'paddy'],[690,'edge'],[708,'town'],[830,'town']].map(([t,k])=>[t<0?t*4:X(t),k]);
const land=x=>{let k='town';for(const[a,b]of LAND)if(x>=a)k=b;else break;return k};
// the sky at an hour
const SKY=[[h(20,50),'#0a1232','#16234f','#2f3d6c'],[h(23,30),'#080f2b','#122049','#263a66'],[h(3,40),'#070d25','#101c40','#20315a'],[h(5,5),'#0f173c','#262f63','#4d4c7c'],[h(5,35),'#26346d','#57558b','#b1788c'],[h(5,58),'#4a62a0','#9c86a8','#ef9f86'],[h(6,24),'#7c9ccb','#d8b7b5','#ffc78e'],[h(6,50),'#93bbdf','#efd3ba','#ffe0a0']];
const hex=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),blend=(a,b,t)=>{const p=hex(a),q=hex(b);return p.map((v,i)=>Math.round(lerp(v,q[i],t)))};
const sky=m=>{let i=1;while(i<SKY.length-1&&SKY[i][0]<m)i++;const a=SKY[i-1],b=SKY[i],t=clamp((m-a[0])/(b[0]-a[0]),0,1);return[1,2,3].map(k=>blend(a[k],b[k],t))},day=m=>{const u=clamp((m-h(5,22))/(h(6,30)-h(5,22)),0,1);return u*u*(3-2*u)};
// where things stand in the sky over 13 north, 77 east, in the night of 27 December 2026
const R=Math.PI/180,LAT=13*R,AZ0=95*R,lst=m=>((2.895+(m-h(20,50))/60*1.0027379)%24)*15;
function place(ra,de,m){const H=(lst(m)-ra)*R,d=de*R,s=Math.sin(d)*Math.sin(LAT)+Math.cos(d)*Math.cos(LAT)*Math.cos(H),e=-Math.cos(d)*Math.sin(H),n=Math.sin(d)*Math.cos(LAT)-Math.cos(d)*Math.sin(LAT)*Math.cos(H);const f=e*Math.sin(AZ0)+n*Math.cos(AZ0),r=e*Math.cos(AZ0)-n*Math.sin(AZ0);return f<.12?null:[r/f,s/f,Math.asin(s)/R]} // right, up, and the height in degrees
const moonAt=m=>{const u=(m-h(20,50))/600;return[lerp(149,152.8,u),lerp(12.2,9.9,u)]},WANDER={Jupiter:[149.2,13.5],Mars:[162.1,11],Venus:[228,-14.4],Sun:[276.8,-23.3]};
const api={END,X,speed,clock,land,LAND,sky,day,place,moonAt,WANDER,h,lerp,clamp,at};if(typeof module!=='undefined')module.exports=api;else window.Line=api})();
