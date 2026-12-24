// points -> a smooth path; corners stay sharp. Shared by the page and by the contact sheet.
function smooth(p){let d='M'+p[0][0].toFixed(1)+' '+p[0][1].toFixed(1);const q=(a,b)=>Math.pow(Math.hypot(a[0]-b[0],a[1]-b[1]),.5)||.001;
 for(let i=0;i<p.length-1;i++){const b=p[i],c=p[i+1],a=b[2]||i===0?b:p[i-1],e=c[2]||i===p.length-2?c:p[i+2];let m1=[(c[0]-b[0]),(c[1]-b[1])],m2=m1.slice();const t1=q(a,b),t2=q(b,c),t3=q(c,e);
  if(a!==b)m1=[0,1].map(k=>t2*((b[k]-a[k])/t1-(c[k]-a[k])/(t1+t2)+(c[k]-b[k])/t2));if(e!==c)m2=[0,1].map(k=>t2*((c[k]-b[k])/t2-(e[k]-b[k])/(t2+t3)+(e[k]-c[k])/t3));
  d+=`C${(b[0]+m1[0]/3).toFixed(1)} ${(b[1]+m1[1]/3).toFixed(1)} ${(c[0]-m2[0]/3).toFixed(1)} ${(c[1]-m2[1]/3).toFixed(1)} ${c[0].toFixed(1)} ${c[1].toFixed(1)}`}return d}
if(typeof module!=='undefined')module.exports=smooth;
