{
const $=id=>document.getElementById(id);
const go=$('go'),goTxt=$('goTxt'),note=$('note'),ring=$('ring'),logEl=$('log');

/* ---------- settings ---------- */
const MODELS=['gemini-flash-lite-latest','gemini-3.5-flash-lite','gemini-3.1-flash-lite','gemini-flash-latest'];
const API='https://generativelanguage.googleapis.com/v1beta/models/';
const RATE=16000,END_SILENCE=800,MAX_SEG=15000,MIN_VOICE=300,CALL_TIMEOUT=12000;

const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};

/* ---------- small diagnostic log: open the app address with #log to read it ---------- */
let LOG=[];try{LOG=JSON.parse(store.get('savta-log')||'[]')}catch(e){}
function log(...a){const t=new Date();LOG.push(t.toLocaleTimeString('en-US',{hour12:false})+' '+a.join(' '));if(LOG.length>300)LOG=LOG.slice(-300);store.set('savta-log',JSON.stringify(LOG))}
function showLog(){if(location.hash==='#log'){document.body.classList.add('log');logEl.textContent=LOG.slice().reverse().join('\n')||'(empty)'}}

/* ---------- key ---------- */
const IOS=/iPad|iPhone|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
if(IOS){const l=document.querySelector('link[rel=manifest]');if(l)l.remove()}
let KEY='';
function readKey(){const m=location.hash.match(/k=([\w.-]+)/);if(m){KEY=m[1];store.set('savta-key',KEY);if(!IOS)history.replaceState(null,'',location.pathname+location.search);return true}return false}
if(!readKey())KEY=store.get('savta-key')||'';
window.addEventListener('hashchange',()=>{readKey();showLog()});
showLog();
let model=MODELS.includes(store.get('savta-model'))?store.get('savta-model'):MODELS[0];

/* ---------- screen ---------- */
let on=false;
function label(he,en){goTxt.textContent=he;const s=document.createElement('small');s.textContent=en;goTxt.appendChild(s)}
function setNote(t){note.textContent=t||''}
function setOn(v){on=v;document.body.classList.toggle('on',v);v?label('מקשיב…','Listening · tap to stop'):label('לחצי כאן להתחיל','Tap to start');if(!v){ring.style.transform='scale(.6)';setNote('')}}
if(!KEY)setNote('פתחו את הקישור מהמייל · Open the link from the email');

/* ---------- speech out (queued, never cut off) ---------- */
let voices=[],speakingUntil=0,quietUntil=0,lastSaid='',lastLang='';
const loadVoices=()=>{try{voices=speechSynthesis.getVoices()}catch(e){}};
loadVoices();try{speechSynthesis.onvoiceschanged=loadVoices}catch(e){}
function pickVoice(lang){const p=lang.slice(0,2);const ok=voices.filter(v=>(v.lang||'').toLowerCase().replace('_','-').startsWith(p));return ok.find(v=>v.localService)||ok[0]||null}
function say(text,lang){
  if(!text)return;
  lastSaid=text;lastLang=lang;
  const est=text.length*(lang==='he-IL'?90:70)+1200;
  const begin=Math.max(Date.now(),speakingUntil);
  speakingUntil=begin+est;quietUntil=speakingUntil+400;
  const attempt=(n)=>{
    try{
      const u=new SpeechSynthesisUtterance(text);u.lang=lang;u.rate=lang==='he-IL'?.92:.95;u.volume=1;
      const v=pickVoice(lang);if(v)u.voice=v;
      let started=false;
      u.onstart=()=>{started=true};
      u.onend=()=>{log('tts done',lang);if(!speechSynthesis.pending){speakingUntil=Date.now();quietUntil=Date.now()+400}};
      u.onerror=e=>{log('tts error',lang,e.error||'');if(!started&&n<1)setTimeout(()=>attempt(n+1),300)};
      speechSynthesis.resume();speechSynthesis.speak(u);
      /* Chrome sometimes swallows an utterance: if it never starts, try once more */
      setTimeout(()=>{if(!started&&!speechSynthesis.speaking&&n<1){log('tts retry',lang);attempt(n+1)}},Math.max(2500,begin-Date.now()+2500));
    }catch(e){log('tts exc',e.message)}
  };
  attempt(0);
  if(!pickVoice(lang))log('no voice for',lang);
}

/* ---------- keep the screen and audio alive ---------- */
let wake=null;
async function keepAwake(){try{if('wakeLock' in navigator&&!wake&&!document.hidden){wake=await navigator.wakeLock.request('screen');wake.addEventListener('release',()=>{wake=null})}}catch(e){}}

/* ---------- microphone ---------- */
let stream=null,ctx=null,proc=null,lastFrame=0,starting=false;
async function openMic(){
  closeMic();
  ctx=new (window.AudioContext||window.webkitAudioContext)();
  stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true,channelCount:1}});
  stream.getAudioTracks().forEach(t=>{t.onended=()=>{log('mic ended');if(on)restartMic()};t.onmute=()=>log('mic muted');t.onunmute=()=>log('mic unmuted')});
  const src=ctx.createMediaStreamSource(stream);
  proc=ctx.createScriptProcessor(4096,1,1);
  src.connect(proc);const mute=ctx.createGain();mute.gain.value=0;proc.connect(mute);mute.connect(ctx.destination);
  proc.onaudioprocess=e=>{lastFrame=Date.now();onFrame(e.inputBuffer.getChannelData(0),ctx.sampleRate)};
  window.__keep=[src,proc,mute];
  if(ctx.state!=='running')await ctx.resume().catch(()=>{});
  lastFrame=Date.now();seg=null;pre=[];
}
function closeMic(){
  try{proc&&(proc.onaudioprocess=null,proc.disconnect())}catch(e){}
  try{stream&&stream.getTracks().forEach(t=>t.stop())}catch(e){}
  try{ctx&&ctx.close()}catch(e){}
  proc=stream=ctx=null;
}
async function restartMic(){
  if(starting||!on)return;starting=true;log('mic restart');
  try{await openMic()}catch(e){log('mic restart failed',e.name||e.message);setNote('לחצי שוב · Tap again');stop()}
  starting=false;
}
async function start(){
  if(!KEY){setNote('פתחו את הקישור מהמייל · Open the link from the email');return}
  try{const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}catch(e){}
  setOn(true);setNote('');
  try{await openMic()}catch(e){log('mic failed',e.name||e.message);setOn(false);setNote('צריך לאשר מיקרופון · Please allow the microphone');return}
  keepAwake();log('start',model);
}
function stop(){on=false;closeMic();try{wake&&wake.release()}catch(e){}wake=null;setOn(false);log('stop')}
go.addEventListener('click',()=>{on?stop():start()});

/* watchdog: every 3 s make sure nothing has stalled */
setInterval(()=>{
  if(!on)return;
  keepAwake();
  if(ctx&&ctx.state!=='running'&&!document.hidden){log('audio resume',ctx.state);ctx.resume().catch(()=>{})}
  if(!document.hidden&&Date.now()-lastFrame>4000){log('no audio frames');restartMic()}
  if(busy&&Date.now()-busySince>CALL_TIMEOUT*2+5000){log('pump stuck, reset');try{ctrl&&ctrl.abort()}catch(e){}busy=false;pump()}
  if(speechSynthesis.speaking&&Date.now()>speakingUntil+8000){log('tts stuck, reset');speechSynthesis.cancel();speakingUntil=Date.now();quietUntil=Date.now()}
  if(speechSynthesis.speaking)speechSynthesis.resume();
  if(!navigator.onLine)setNote('אין אינטרנט · No internet');else if(note.textContent.startsWith('אין אינטרנט'))setNote('');
},3000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&on){keepAwake();if(ctx)ctx.resume().catch(()=>{});lastFrame=Date.now()}});

/* ---------- voice detection ---------- */
let noise=0.008,pre=[],seg=null,above=0;
function downsample(x,sr){
  const r=sr/RATE,n=Math.floor(x.length/r),o=new Float32Array(n);
  for(let i=0;i<n;i++){const a=Math.floor(i*r),b=Math.min(x.length,Math.floor((i+1)*r));let s=0;for(let j=a;j<b;j++)s+=x[j];o[i]=s/Math.max(1,b-a)}
  return o;
}
function onFrame(x,sr){
  let s=0;for(let i=0;i<x.length;i++)s+=x[i]*x[i];
  const rms=Math.sqrt(s/x.length),ms=x.length/sr*1000;
  const th=Math.min(0.04,Math.max(0.005,noise*2.8));
  ring.style.transform='scale('+Math.min(1.3,.6+rms/th*.25).toFixed(2)+')';
  const f=downsample(x,sr),nowT=Date.now(),talking=nowT<quietUntil;
  /* keep listening while the tablet talks, so nobody gets cut off; the tablet's own voice is filtered out later */
  if(!seg){
    /* follow the room's background level, but only from frames that are clearly not speech */
    if(!talking){if(rms<noise)noise=noise*0.8+rms*0.2;else if(rms<th)noise=Math.min(0.015,noise*0.995+rms*0.005)}
    pre.push(f);if(pre.length>4)pre.shift();
    above=rms>th?above+1:0;
    if(above>=2){seg={frames:pre.slice(),voice:ms*2,sil:0,len:ms*pre.length,th,echo:talking?lastSaid:'',echoLang:talking?lastLang:''};pre=[];above=0}
    return;
  }
  seg.frames.push(f);seg.len+=ms;if(talking&&!seg.echo){seg.echo=lastSaid;seg.echoLang=lastLang}
  if(rms>seg.th*0.6){seg.sil=0;seg.voice+=ms}else seg.sil+=ms;
  if(seg.sil>=END_SILENCE||seg.len>=MAX_SEG){
    const done=seg;seg=null;
    if(done.voice>=MIN_VOICE){queue.push({wav:toWav(done.frames),sec:(done.len/1000).toFixed(1),echo:done.echo,echoLang:done.echoLang});if(queue.length>4)queue.splice(0,queue.length-4);pump()}
  }
}

/* ---------- wav (normalised so quiet voices are loud enough) ---------- */
function toWav(frames){
  const n=frames.reduce((a,f)=>a+f.length,0);let peak=0.05;
  for(const f of frames)for(let i=0;i<f.length;i++){const a=Math.abs(f[i]);if(a>peak)peak=a}
  const g=Math.min(8,0.9/peak);
  const buf=new ArrayBuffer(44+n*2),v=new DataView(buf);
  const w=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n*2,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);
  v.setUint32(24,RATE,true);v.setUint32(28,RATE*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*2,true);
  let o=44;for(const f of frames)for(let i=0;i<f.length;i++){const s=Math.max(-1,Math.min(1,f[i]*g));v.setInt16(o,s<0?s*0x8000:s*0x7fff,true);o+=2}
  const u=new Uint8Array(buf);let b='';for(let i=0;i<u.length;i+=0x8000)b+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));
  return btoa(b);
}

/* ---------- translate ---------- */
let history2=[],queue=[],busy=false,busySince=0,ctrl=null;
const SCHEMA={type:'OBJECT',properties:{speech:{type:'BOOLEAN'},spoken:{type:'STRING',enum:['he','en']},hebrew:{type:'STRING'},english:{type:'STRING'}},required:['speech','spoken','hebrew','english']};
function prompt(echo){
  const c=history2.slice(-6).map(h=>h.spoken==='he'?'Grandma (Hebrew): '+h.hebrew:'Family (English): '+h.english).join('\n')||'(just starting)';
  return `You are a live interpreter at a family table. One side is an 89-year-old grandmother who speaks Hebrew; the other side speaks English. Listen to the audio clip.
1. If there is any intelligible human speech in it, even quiet, short, slurred or partial, set speech=true. Set speech=false only for pure silence, noise, coughing, or a TV/radio in the background.
2. Decide whether the speaker spoke Hebrew or English (if mixed, the main language) and set spoken to "he" or "en".
3. Write what they said in natural Hebrew AND natural English: one is the faithful transcript, the other the translation. If some words were unclear, fill the gaps with the most likely meaning given the conversation. Never add notes, brackets, alternatives or questions. Use warm, simple everyday words. Hebrew endearments such as מותק, חמודי, נשמה, יקירי mean sweetie/honey/darling, not names.

${echo?`\nThe start of this clip may also contain the tablet's own synthetic voice reading the previous translation: "${echo}". Ignore only the words of that sentence. Any other words in the clip, in either language, come from a real person: transcribe and translate them as usual, even if they overlap with or sound similar to that voice. Only if that sentence is all there is, set speech=false.\n`:''}
Recent conversation:
${c}`;
}
async function callModel(b64,m,echo){
  ctrl=new AbortController();const t=setTimeout(()=>ctrl.abort(),CALL_TIMEOUT);
  try{
    const body={contents:[{role:'user',parts:[{text:prompt(echo)},{inline_data:{mime_type:'audio/wav',data:b64}}]}],
      generationConfig:{temperature:0.2,responseMimeType:'application/json',responseSchema:SCHEMA}};
    const r=await fetch(API+m+':generateContent',{method:'POST',signal:ctrl.signal,headers:{'Content-Type':'application/json','x-goog-api-key':KEY},body:JSON.stringify(body)});
    if(!r.ok){const tx=await r.text().catch(()=>'');const e=new Error(tx.slice(0,1500));e.status=r.status;throw e}
    const j=await r.json();
    const txt=(j.candidates&&j.candidates[0]&&j.candidates[0].content&&j.candidates[0].content.parts||[]).map(p=>p.text||'').join('');
    return JSON.parse(txt);
  }catch(e){if(e.name==='AbortError'){const x=new Error('timeout');x.status=408;throw x}if(e instanceof SyntaxError){const x=new Error('bad json');x.status=502;throw x}throw e}
  finally{clearTimeout(t)}
}
/* preferred model first; if it is busy, slow or retired, try the next */
async function translate(b64,echo){
  let last,daily=0;
  for(const m of [model,...MODELS.filter(x=>x!==model)]){
    try{const r=await callModel(b64,m,echo);if(m!==model&&last&&last.status===404){model=m;store.set('savta-model',m)}return r}
    catch(e){
      last=e;log('call',m,e.status||e.name,(e.message||'').slice(0,60));
      if(e.status===429&&/PerDay/i.test(e.message||''))daily++;
      if(!e.status)throw e; /* offline */
      if(e.status===404||e.status===408||e.status===429||e.status>=500||(e.status===400&&/model/i.test(e.message)&&!/key/i.test(e.message)))continue;
      throw e;
    }
  }
  /* the two everyday models are both out for the day */
  if(last&&last.status===429&&daily>=2)last.message='PerDay '+last.message;
  throw last;
}
const words=t=>(t||'').toLowerCase().replace(/[^\p{L}\p{N}\s]/gu,' ').split(/\s+/).filter(Boolean);
function isEcho(r,echo,lang){
  if(!echo)return false;
  if(r.spoken!==(lang==='he-IL'?'he':'en'))return false;
  const said=new Set(words(echo)),got=words(lang==='he-IL'?r.hebrew:r.english);if(!got.length)return true;
  return got.filter(w=>said.has(w)).length/got.length>0.5;
}
/* daily free limit used up: say so out loud (at most every 20 min) instead of going silent */
let lastLimitAlert=0;
function limitHit(){
  setNote('נגמר להיום, יעבוד שוב מחר · Daily limit reached, works again tomorrow');
  if(Date.now()-lastLimitAlert<20*60000)return;lastLimitAlert=Date.now();log('DAILY LIMIT REACHED');
  say('המתרגם הגיע למגבלה היומית. הוא יעבוד שוב מחר בבוקר.','he-IL');
  say('The translator has reached its daily limit. It will work again tomorrow morning.','en-US');
}
async function pump(){
  if(busy)return;busy=true;
  while(queue.length&&on){
    const item=queue.shift();busySince=Date.now();
    let tries=0;
    for(;;){
      try{
        const t0=Date.now();
        const r=await translate(item.wav,item.echo);if(r&&!r.speech)log('no speech',item.sec+'s');
        if(r)r.spoken=r.spoken==='en'?'en':'he';
        if(r&&r.speech&&isEcho(r,item.echo,item.echoLang)){log('own voice ignored',item.sec+'s','|',(r.english||'').slice(0,50));break}
        if(r&&r.speech&&r.hebrew&&r.english){history2.push(r);if(history2.length>40)history2.shift();
          log('ok',item.sec+'s',(Date.now()-t0)+'ms',r.spoken,'|',r.hebrew.slice(0,60),'|',r.english.slice(0,60));
          if(!/נגמר/.test(note.textContent))setNote('');
          say(r.spoken==='he'?r.english:r.hebrew,r.spoken==='he'?'en-US':'he-IL');
        }
        break;
      }catch(e){
        if(!e.status&&tries<2){tries++;log('offline, retry');await new Promise(r=>setTimeout(r,3000));continue}
        const daily=e.status===429&&/^PerDay /.test(e.message||'');
        if(daily){limitHit();break}
        if(e.status===429&&tries<2){tries++;await new Promise(r=>setTimeout(r,4000*tries));continue}
        log('failed',e.status||e.name,(e.message||'').slice(0,80));
        if(e.status===429){setNote('עמוס, נסו שוב בעוד דקה · Busy, try again in a minute');say('רגע, נסו שוב בעוד דקה','he-IL')}
        else if(e.status===400||e.status===403)setNote('בעיה במפתח, תתקשרי לגיל · Key problem, call Gil');
        else if(!e.status)setNote('אין אינטרנט · No internet');
        break;
      }
    }
  }
  busy=false;
}

if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').then(r=>r.update()).catch(()=>{});
}
