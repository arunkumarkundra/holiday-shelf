# Renders the town's sounds to wav files, so that ears.py can measure them.
from playwright.sync_api import sync_playwright
import base64,sys
J="""async name=>{const f=(k,o={})=>({k,w:null,q:null,lv:0,why:null,...o}),sr=44100,D={chain:26,night:14,train:12,song:16,dawn:8}[name],ac=new OfflineAudioContext(2,sr*D,sr),K=Hum.make(ac,ac.destination);const a=K.air();
if(name==='chain'){let t=.4;t=K.whisper(f('train'),'raju',t)+.5;for(const[id,r,o]of[['raju','kittu',{lv:1}],['salma','murugan',{lv:1,why:'love'}],['vasanthi','gopal',{lv:2,why:'worry'}],['gopal','thangam',{lv:2,why:'money'}],['thangam','meenu',{lv:2,why:'crime'}],['meenu','cyril',{lv:0,mis:true}],['cyril','bose',{lv:3,why:'film'}]]){t=K.say(f('train',o),id,t)+.12;t=K.reply(r,0,t)+.45}}
if(name==='night'){a.night(1);K.crowd(f('wish',{lv:2}),Array(24).fill(0),.5)}
if(name==='train')K.train(.3);if(name==='song')K.song(f('sing'),'salma',.3);if(name==='dawn')K.dawn(f('gold',{lv:1}),.3);
const b=await ac.startRendering(),n=b.length,L=b.getChannelData(0),R=b.getChannelData(1),o=new Int16Array(n*2);let pk=0;for(let i=0;i<n;i++){pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]));o[i*2]=Math.max(-1,Math.min(1,L[i]))*32767;o[i*2+1]=Math.max(-1,Math.min(1,R[i]))*32767}const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return[pk,btoa(s)]}"""
import wave
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.on('pageerror',lambda e:print(e)); g.goto('http://localhost:8150/banyan-halt/'); g.wait_for_timeout(500)
    for n in('chain','night','train','song','dawn'):
        pk,d=g.evaluate(J,n); w=wave.open(f'/tmp/hum_{n}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes(base64.b64decode(d)); w.close(); print(n,'peak',round(pk,3))
    b.close()
