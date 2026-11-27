{
const $=id=>document.getElementById(id);
const go=$('go'),goTxt=$('goTxt'),now=$('now'),who=$('who'),heEl=$('he'),enEl=$('en'),status=$('status'),hist=$('hist'),msg=$('msg'),snd=$('snd'),main=$('main'),lvl=$('lvl');

/* ---------- settings ---------- */
const MODELS=['gemini-flash-lite-latest','gemini-3.5-flash-lite','gemini-3.1-flash-lite','gemini-flash-latest','gemini-3.8-flash'];
const API='https://generativelanguage.googleapis.com/v1beta/models/';
const RATE=16000,END_SILENCE=900,MAX_SEG=20000,MIN_VOICE=350;

const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
let KEY='';
const hm=location.hash.match(/k=([\w.-]+)/);
/* iPad/iPhone keep home-screen apps' storage separate from Safari, so there the key stays in the address the icon opens */
const IOS=/iPad|iPhone|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
if(IOS){const l=document.querySelector('link[rel=manifest]');if(l)l.remove()}
if(hm){KEY=hm[1];store.set('savta-key',KEY);if(!IOS)history.replaceState(null,'',location.pathname+location.search)}
else KEY=store.get('savta-key')||'';
window.addEventListener('hashchange',()=>{const m=location.hash.match(/k=([\w.-]+)/);if(m){KEY=m[1];store.set('savta-key',KEY);history.replaceState(null,'',location.pathname+location.search);setMsg('')}});
let model=MODELS.includes(store.get('savta-model'))?store.get('savta-model'):MODELS[0];

let sound=store.get('savta-snd')!=='0';
let on=false,stream=null,ctx=null,proc=null,wake=null,quietUntil=0,history2=[],queue=[],busy=false;

const setMsg=t=>{msg.textContent=t||''};
const setStatus=t=>{status.textContent=t||''};
function setGo(he,en){goTxt.textContent=he;const s=document.createElement('small');s.textContent=en;goTxt.appendChild(s)}
function setSound(v){sound=v;snd.setAttribute('aria-pressed',String(v));store.set('savta-snd',v?'1':'0');if(!v)try{speechSynthesis.cancel()}catch(e){}}
setSound(sound);
snd.addEventListener('click',()=>setSound(!sound));
if(!KEY)setMsg('פתחו את הקישור מהמייל פעם אחת · Open the link from the email once');

/* ---------- speech out ---------- */
let voices=[];
const loadVoices=()=>{try{voices=speechSynthesis.getVoices()}catch(e){}};
loadVoices();try{speechSynthesis.onvoiceschanged=loadVoices}catch(e){}
function say(text,lang){
  if(!sound||!text)return;
  try{
    speechSynthesis.cancel();
    const u=new SpeechSynthesisUtterance(text);u.lang=lang;u.rate=lang==='he-IL'?.9:.95;u.volume=1;
    const v=voices.find(v=>(v.lang||'').toLowerCase().replace('_','-').startsWith(lang.slice(0,2)));if(v)u.voice=v;
    quietUntil=Date.now()+Math.min(60000,text.length*100+2500);
    u.onend=u.onerror=()=>{quietUntil=Date.now()+600};
    speechSynthesis.speak(u);
  }catch(e){quietUntil=0}
}

/* ---------- screen on ---------- */
async function keepAwake(){try{if('wakeLock' in navigator&&!wake){wake=await navigator.wakeLock.request('screen');wake.addEventListener('release',()=>{wake=null})}}catch(e){}}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&on){keepAwake();if(ctx&&ctx.state!=='running')ctx.resume().catch(()=>{})}});

/* ---------- start / stop ---------- */
function setOn(v){
  on=v;document.body.classList.toggle('on',v);
  if(v){document.body.classList.remove('idle');setGo('מקשיב… לחצי לעצור','Listening… tap to stop');setMsg('')}
  else{setGo('לחצי כאן להתחיל','Tap to start');if(!history2.length)document.body.classList.add('idle');lvl.style.width='0'}
}
async function start(){
  if(!KEY){setMsg('פתחו את הקישור מהמייל פעם אחת · Open the link from the email once');return}
  try{const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}catch(e){}
  try{
    ctx=new (window.AudioContext||window.webkitAudioContext)();
    stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true,channelCount:1}});
  }catch(e){setMsg('צריך לאשר מיקרופון · Please allow the microphone');stop();return}
  stream.getAudioTracks().forEach(t=>t.addEventListener('ended',()=>{stop();setGo('לחצי כאן להמשיך','Tap to continue')}));
  const src=ctx.createMediaStreamSource(stream);
  proc=ctx.createScriptProcessor(4096,1,1);
  src.connect(proc);const mute=ctx.createGain();mute.gain.value=0;proc.connect(mute);mute.connect(ctx.destination);
  proc.onaudioprocess=e=>onFrame(e.inputBuffer.getChannelData(0),ctx.sampleRate);
  if(ctx.state!=='running')await ctx.resume().catch(()=>{});
  keepAwake();setOn(true);
  if(!history2.length)setStatus('דברו בעברית או באנגלית · Speak Hebrew or English');
}
function stop(){
  try{proc&&(proc.onaudioprocess=null,proc.disconnect())}catch(e){}
  try{stream&&stream.getTracks().forEach(t=>t.stop())}catch(e){}
  try{ctx&&ctx.close()}catch(e){}
  proc=stream=ctx=null;seg=null;
  try{wake&&wake.release()}catch(e){}wake=null;
  setOn(false);
}
go.addEventListener('click',()=>{on?stop():start()});

/* ---------- voice detection ---------- */
let noise=0.01,pre=[],seg=null,above=0;
function downsample(x,sr){
  const r=sr/RATE,n=Math.floor(x.length/r),o=new Float32Array(n);
  for(let i=0;i<n;i++){const a=Math.floor(i*r),b=Math.min(x.length,Math.floor((i+1)*r));let s=0;for(let j=a;j<b;j++)s+=x[j];o[i]=s/Math.max(1,b-a)}
  return o;
}
function onFrame(x,sr){
  let s=0;for(let i=0;i<x.length;i++)s+=x[i]*x[i];
  const rms=Math.sqrt(s/x.length),ms=x.length/sr*1000;
  const th=Math.max(0.006,noise*3);
  lvl.style.width=Math.min(100,rms/th*45)+'%';
  if(Date.now()<quietUntil){seg=null;pre=[];above=0;return}
  const f=downsample(x,sr);
  if(!seg){
    noise=rms<noise?noise*0.7+rms*0.3:noise*0.99+rms*0.01;
    pre.push(f);if(pre.length>4)pre.shift();
    above=rms>th?above+1:0;
    if(above>=2){seg={frames:pre.slice(),voice:ms*2,sil:0,len:ms*pre.length,th};pre=[];above=0}
    return;
  }
  seg.frames.push(f);seg.len+=ms;
  if(rms>seg.th*0.7){seg.sil=0;seg.voice+=ms}else seg.sil+=ms;
  if(seg.sil>=END_SILENCE||seg.len>=MAX_SEG){
    const done=seg;seg=null;
    if(done.voice>=MIN_VOICE){queue.push(toWav(done.frames));pump()}
  }
}

/* ---------- wav ---------- */
function toWav(frames){
  const n=frames.reduce((a,f)=>a+f.length,0),buf=new ArrayBuffer(44+n*2),v=new DataView(buf);
  const w=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n*2,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);
  v.setUint32(24,RATE,true);v.setUint32(28,RATE*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*2,true);
  let o=44;for(const f of frames)for(let i=0;i<f.length;i++){const s=Math.max(-1,Math.min(1,f[i]*1.6));v.setInt16(o,s<0?s*0x8000:s*0x7fff,true);o+=2}
  const u=new Uint8Array(buf);let b='';for(let i=0;i<u.length;i+=0x8000)b+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));
  return btoa(b);
}

/* ---------- translate ---------- */
const SCHEMA={type:'OBJECT',properties:{speech:{type:'BOOLEAN'},spoken:{type:'STRING',enum:['he','en']},hebrew:{type:'STRING'},english:{type:'STRING'}},required:['speech','spoken','hebrew','english']};
function prompt(){
  const ctxt=history2.slice(-5).map(h=>h.spoken==='he'?'Grandma (Hebrew): '+h.hebrew:'Family (English): '+h.english).join('\n')||'(just starting)';
  return `You are a live interpreter at a family table. One side is an 89-year-old grandmother who speaks Hebrew; the other side speaks English. Listen to the audio clip.
1. If it has no clear human speech meant for the conversation (silence, noise, a cough, a TV in the background, a few unclear sounds), set speech=false and leave the texts empty.
2. Otherwise decide whether the speaker spoke Hebrew or English (if mixed, the main language) and set spoken to "he" or "en".
3. Write what they said in natural Hebrew AND natural English: one is the faithful transcript, the other the translation. If some words were unclear, fill the gaps with the most likely meaning given the conversation. Never add notes, brackets, alternatives or questions. Use warm, simple everyday words. Hebrew endearments such as מותק, חמודי, נשמה, יקירי mean sweetie/honey/darling, not names.

Recent conversation:
${ctxt}`;
}
async function callModel(b64,m){
  const body={contents:[{role:'user',parts:[{text:prompt()},{inline_data:{mime_type:'audio/wav',data:b64}}]}],
    generationConfig:{temperature:0.2,responseMimeType:'application/json',responseSchema:SCHEMA}};
  const r=await fetch(API+m+':generateContent',{method:'POST',headers:{'Content-Type':'application/json','x-goog-api-key':KEY},body:JSON.stringify(body)});
  if(!r.ok){const t=await r.text().catch(()=>'');const e=new Error(t.slice(0,300));e.status=r.status;throw e}
  const j=await r.json();
  const txt=(j.candidates&&j.candidates[0]&&j.candidates[0].content&&j.candidates[0].content.parts||[]).map(p=>p.text||'').join('');
  return JSON.parse(txt);
}
/* try the preferred model; if it is busy or retired, fall through to the next one */
async function translate(b64){
  let last;
  for(const m of [model,...MODELS.filter(x=>x!==model)]){
    try{const r=await callModel(b64,m);if(m!==model&&last&&last.status===404){model=m;store.set('savta-model',m)}return r}
    catch(e){
      last=e;
      if(e.status===404||e.status===429||e.status>=500||(e.status===400&&/model/i.test(e.message)&&!/key/i.test(e.message)))continue;
      throw e;
    }
  }
  throw last;
}
function render(){
  const r=history2[history2.length-1];if(!r)return;
  now.hidden=false;setStatus('');
  who.textContent=r.spoken==='he'?'נאמר בעברית · Said in Hebrew':'נאמר באנגלית · Said in English';
  heEl.textContent=r.hebrew;enEl.textContent=r.english;
  hist.textContent='';
  history2.slice(-30,-1).reverse().forEach(h=>{
    const li=document.createElement('li');
    const a=document.createElement('p');a.className='h';a.dir='rtl';a.textContent=h.hebrew;
    const b=document.createElement('p');b.className='e';b.dir='ltr';b.textContent=h.english;
    li.append(a,b);hist.appendChild(li);
  });
  main.scrollTop=0;
}
async function pump(){
  if(busy)return;busy=true;
  while(queue.length){
    const b64=queue.shift();let tries=0;
    setStatus('מתרגם… · Translating…');
    for(;;){
      try{
        const r=await translate(b64);
        if(r&&r.speech&&r.hebrew&&r.english){r.spoken=r.spoken==='en'?'en':'he';history2.push(r);if(history2.length>60)history2.shift();render();setMsg('');
          say(r.spoken==='he'?r.english:r.hebrew,r.spoken==='he'?'en-US':'he-IL')}
        break;
      }catch(e){
        if(e.status===429&&tries<3){tries++;setStatus('רגע… · One moment…');await new Promise(r=>setTimeout(r,5000*tries));continue}
        if(e.status===400||e.status===403)setMsg('בעיה במפתח, תתקשרי לגיל · Key problem, please call Gil');
        else if(e.status===429)setMsg('יותר מדי לרגע, נסו שוב בעוד דקה · Too busy, try again in a minute');
        else if(!navigator.onLine||!e.status)setMsg('אין אינטרנט · No internet connection');
        else setMsg('לא הצלחתי לתרגם, נסו שוב · Could not translate, please say it again');
        console.warn(e.status,e.message);
        break;
      }
    }
    setStatus(history2.length?'':'דברו בעברית או באנגלית · Speak Hebrew or English');
  }
  busy=false;
}

if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
}
