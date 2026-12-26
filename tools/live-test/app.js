'use strict';
const $ = id => document.getElementById(id);
const key = location.hash.slice(1);
const rate = 16000, max = rate * 600;
const chunk = () => ($("longer").checked ? 8 : 5)*rate;
const buffer = new Int16Array(max);
const stamp = seconds => clock(seconds)+'.'+Math.floor(seconds*10)%10;
const clock = seconds => [Math.floor(seconds/60), Math.floor(seconds%60)].map(x=>String(x).padStart(2,'0')).join(':');
let source = 'mic', length = 0, cursor = 0, run = 0, busy = false, live = false;
let stream, context, node, url, abort, pending = 0, jobs = Promise.resolve(), errors = false;
const message = text => $('state').textContent = text;
let changes=0, sections=[];
function controls() {
  const contextMode=$('b').value==='context';
  $('reviewNote').hidden=!$('compare').checked || (!contextMode && $('b').value!=='review');
  $('reviewNote').textContent=length && !busy
    ? (errors?'Review incomplete · ':'')+changes+' revised · '+(contextMode?'Use Alternate to compare another reading where available. Original undoes a change.':'Replay highlighted suggestions to verify.')
    : contextMode ? 'After recording, the second pass checks pairs of sections together. Replay a timestamp before choosing a reading.'
    : 'Second pass checks each section against the audio. Your first draft stays unchanged.';
  for (const id of ['mic','saved','upload','file','sample','compare','a','b','longer','consent']) $(id).disabled = busy;
  $('again').disabled = busy || !length;
  $('go').disabled = busy && !live;
  $('go').classList.toggle('stop',busy);
  $('go').textContent = live ? '■  Stop recording' : busy ? 'Working…' : source==='mic' ? '●  Start recording' : 'Transcribe';
  $('second').hidden = !$('compare').checked;
  $('cards').classList.toggle('single', !$('compare').checked);
  $('hint').hidden = !!url;
  $('player').hidden = !url;
  score();
}
function draw(samples) {
  const canvas = $('wave'), ctx = canvas.getContext('2d');
  canvas.width = 2 * canvas.clientWidth;
  const count = Math.floor(canvas.width/12);
  for (let i=0;i<count;i++) {
    let peak = 0;
    if (samples) {
      const step = Math.max(1,Math.floor(samples.length/count));
      for(let j=i*step;j<Math.min(samples.length,(i+1)*step);j+=Math.max(1,Math.floor(step/80))) peak=Math.max(peak,Math.abs(samples[j]));
    }
    const height = samples ? 3+Math.min(73,peak/220) : 4;
    ctx.fillStyle = samples ? '#cef698' : '#7bafa1';
    ctx.fillRect(i*12,(80-height)/2,5,height);
  }
}
function release() {
  live=false;
  if(node) { node.port.onmessage=null; node.disconnect(); node=null; }
  if(stream) { stream.getTracks().forEach(track=>track.stop()); stream=null; }
  if(context) { context.close().catch(()=>{}); context=null; }
  $('consent').checked=false;
}
function reset(keep=false) {
  sections=[]; changes=0; ++run; abort?.abort(); abort=new AbortController();
  release(); busy=false; cursor=pending=0; jobs=Promise.resolve(); errors=false;
  $('player').pause();
  for (const k of ['a','b']) { $('out'+k).replaceChildren(); $('copy'+k).disabled=true; }
  if(!keep) {
    $('reference').value='';
    buffer.fill(0,0,length); length=0;
    if(url) URL.revokeObjectURL(url);
    url=null; $('player').removeAttribute('src'); $('player').load();
    $('timer').textContent='00:00'; draw();
  }
  message(!key?'Reopen from the launcher':keep?'Ready to run again':source==='mic'?'Ready to record':'Choose audio');
  controls();
}
function playback() {
  const head=new ArrayBuffer(44), view=new DataView(head);
  for(const [i,s] of [[0,'RIFF'],[8,'WAVEfmt '],[36,'data']])
    for(let j=0;j<s.length;j++) view.setUint8(i+j,s.charCodeAt(j));
  for(const [i,n] of [[4,36+length*2],[16,16],[24,rate],[28,rate*2],[40,length*2]]) view.setUint32(i,n,true);
  for(const [i,n] of [[20,1],[22,1],[32,2],[34,16]]) view.setUint16(i,n,true);
  url=URL.createObjectURL(new Blob([head,buffer.subarray(0,length)],{type:'audio/wav'}));
  $('player').src=url;
  draw(buffer.subarray(0,length));
  $('timer').textContent=clock(length/rate);
}
async function post(path,body) {
  const response=await fetch(path,{method:'POST',headers:{'X-Vartha':key},body,signal:abort.signal});
  if(!response.ok) throw Error('Local request failed');
  return response;
}
function progress() {
  if(live) message('🔴 Recording · '+pending+' pending');
  else if(pending) message('Transcribing · '+pending+' pending');
  else { busy=false; message(errors?'Some sections failed · retry':'Draft ready'); }
  controls();
}
function showChanges(span, before, after) {
  const old=before.split(/\s+/), words=after.split(/\s+/);
  // Longest common subsequence keeps unchanged words unmarked after a merge.
  const dp=Array.from({length:old.length+1},()=>new Uint16Array(words.length+1));
  for(let i=1;i<=old.length;i++) for(let j=1;j<=words.length;j++)
    dp[i][j]=old[i-1]===words[j-1]?1+dp[i-1][j-1]:Math.max(dp[i-1][j],dp[i][j-1]);
  const kept=new Set();
  let i=old.length, j=words.length;
  while(i && j) {
    if(old[i-1]===words[j-1]) { kept.add(--j); i--; }
    else if(dp[i-1][j]>=dp[i][j-1]) i--; else j--;
  }
  span.replaceChildren();
  words.forEach((word,n)=>{
    if(n) span.append(' ');
    if(kept.has(n)) span.append(word);
    else { const mark=document.createElement('mark'); mark.textContent=word; span.append(mark); }
  });
}
function append(k,at,result) {
  const area=$('out'+k), row=document.createElement('div'), seek=document.createElement('button');
  const follow=area.scrollHeight-area.scrollTop-area.clientHeight<55;
  row.className='row'; seek.textContent=stamp(at/rate);
  seek.onclick=()=>{ if(!url) return message('Stop recording to replay');
    $('player').currentTime=at/rate; $('player').play().catch(()=>message('Press play to listen')); };
  const text=document.createElement('span');
  text.textContent=result.text || (result.warning?'':'No speech detected');
  if(result.text) {text.className='speech'; $('copy'+k).disabled=false;}
  if(result.before && result.text!==result.before) {
    changes++; showChanges(text,result.before,result.text);
  }
  row.append(seek,text);
  if(result.before && result.context) {
    const body=document.createElement('div');
    row.append(body); body.append(text);
    const variants=[...new Set([result.text,result.alternative,result.before].filter(Boolean))];
    if(variants.length>1) {
      const options=document.createElement('div');
      options.className='readings';
      const choose=(value)=>{
        changes+=Number(value!==result.before)-Number(text.textContent!==result.before);
        if(value===result.before) text.textContent=value;
        else showChanges(text,result.before,value);
        for(const [index,button] of [...options.children].entries())
          button.setAttribute('aria-pressed',String(variants[index]===value));
        controls();
      };
      for(const value of variants) {
        const button=document.createElement('button');
        button.textContent=value===result.before?'Original':value===result.text?'Suggested':'Alternate';
        button.setAttribute('aria-pressed',String(value===result.text));
        button.onclick=()=>choose(value);
        options.append(button);
      }
      body.append(options);
    } else {
      const same=document.createElement('small'); same.textContent='No other reading found';
      body.append(same);
    }
  }
  if(result.warning) { const warn=document.createElement('em'); warn.className='warn'; warn.textContent=' '+result.warning; row.append(warn); }
  area.append(row); if(follow) area.scrollTop=area.scrollHeight;
}
async function checkDraft(model, draft, pcm) {
  const bytes=new TextEncoder().encode(draft);
  const head=new Uint8Array(4+bytes.length+bytes.length%2);
  new DataView(head.buffer).setUint32(0,bytes.length,true);
  head.set(bytes,4);
  const result=await (await post('/decode/'+model,new Blob([head,pcm]))).json();
  return {...result,before:draft,context:model==='context'};
}
function queueContext() {
  const id=run;
  for(let i=0;i<sections.length;i+=2) {
    const pair=sections.slice(i,i+2);
    pending++;
    jobs=jobs.then(async()=>{
      if(id!==run) return;
      const at=pair[0].at, end=pair[pair.length-1].end;
      const draft=pair.map(s=>s.result?.text).filter(Boolean).join(' ');
      let result={text:draft};
      try {
        if(pair.some(s=>s.result?.warning)) result.warning='Check original section';
        else if(draft && end-at>=1600) {
          const parts=[];
          if(pair.length===2) {
            for(const s of pair) {
              const original=s.result.text;
              if(id!==run) return;
              if(!original || s.end-s.at<1600) parts.push(original);
              else parts.push((await checkDraft('review',original,buffer.subarray(s.at,s.end))).text);
            }
          }
          if(id!==run) return;
          const strict=parts.filter(Boolean).join(' ') || draft;
          result=await checkDraft('context',strict,buffer.subarray(at,end));
          result.before=draft;
        }
      } catch {
        if(id!==run) return;
        errors=true; result.warning='Review failed · original kept';
      }
      if(id!==run) return;
      append('b',at,result); pending--; progress();
    });
  }
}
function queue(end) {
  const at=cursor, id=run;
  cursor=end;
  const section={at,end};
  const paired=$('compare').checked && $('b').value==='context';
  if(paired) sections.push(section);
  for(const k of $('compare').checked && !paired?['a','b']:['a']) {
    const model=$(k).value;
    pending++;
    jobs=jobs.then(async()=>{
      if(id!==run) return;
      let result;
      try {
        const pcm=buffer.subarray(at,end);
        if(model==='review') {
          const first=section.result;
          result=!first?.text || pcm.length<1600?first:await checkDraft('review',first.text,pcm);
        } else result=await (await post('/decode/'+model,pcm)).json();
      }
      catch { if(id!==run) return; errors=true; result={warning:'Model failed. Check the launcher.'}; }
      if(id!==run) return;
      if(k==='a') section.result=result;
      append(k,at,result); pending--; progress();
    });
  }
  progress();
}
// Use the quietest 100 ms interval near each boundary to reduce cut words.
// The same sample range is submitted to both models.
function nextCut() {
  let best = Infinity, cut = cursor + chunk();
  for(let i=cursor+chunk()-rate*($("longer").checked?3:1.5); i<=cursor+chunk()-rate*0.05; i+=320) {
    let power=0;
    for(let j=i-800;j<i+800;j++) power+=buffer[j]*buffer[j];
    if(power<=best) { best=power; cut=i; }
  }
  return cut;
}
function finish() {
  release();
  if(!length) { reset(); message('No audio received'); return; }
  if(!url) playback();
  while(cursor<length) queue(length-cursor<=chunk()+rate ? length : nextCut());
  queueContext();
  progress();
}
async function start(replay=false) {
  if(live) return finish();
  if(busy) return;
  if(!key) return message('Reopen from the launcher');
  if(!replay && source==='mic' && !$('consent').checked) return message('Confirm consent below first');
  if(!replay && source==='upload' && !$('file').files.length) return message('Select an audio file first');
  reset(replay); busy=true; controls();
  if(replay) return finish();
  const id=run;
  try {
    context=new AudioContext({sampleRate:rate});
    if(source!=='mic') {
      message('Reading audio…');
      const file=$('file').files[0];
      if(source==='upload' && file.size>100*1024*1024) throw Error('size');
      const bytes=source==='saved'?await (await post('/sample/'+$('sample').selectedIndex)).arrayBuffer():await file.arrayBuffer();
      if(id!==run) return;
      const audio=await context.decodeAudioData(bytes);
      if(id!==run) return;
      if(audio.length>max) throw Error('size');
      length=audio.length;
      const channels=Array.from({length:audio.numberOfChannels},(_,i)=>audio.getChannelData(i));
      for(let i=0;i<length;i++) {
        let sum=0; for(const channel of channels) sum+=channel[i];
        buffer[i]=Math.max(-32768,Math.min(32767,Math.round(sum*32768/channels.length)));
      }
      return finish();
    }
    $('consent').checked=true;
    message('Waiting for microphone…');
    await context.resume();
    if(id!==run) return;
    await context.audioWorklet.addModule('/capture.js');
    if(id!==run) return;
    const mic=await navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:true}});
    if(id!==run) { mic.getTracks().forEach(t=>t.stop()); return; }
    stream=mic;
    node=new AudioWorkletNode(context,'capture');
    let last=0;
    node.port.onmessage=({data})=>{
      if(!live||id!==run) return;
      for(const x of data) {
        buffer[length++]=Math.max(-32768,Math.min(32767,Math.round(x*32768)));
        if(length===max) return finish();
      }
      // Keep a second of context for the final syllables if Stop is pressed.
      if(length-cursor>=chunk()+rate) queue(nextCut());
      if(length-last>1024) {
        draw(buffer.subarray(Math.max(0,length-8000),length));
        $('timer').textContent=clock(length/rate); last=length;
      }
    };
    stream.getAudioTracks()[0].onended=()=>{if(id===run && live) finish();};
    context.createMediaStreamSource(stream).connect(node);
    node.connect(context.destination);
    live=true; progress();
  } catch(e) {
    if(id!==run) return;
    reset(); message(e.message==='size'?'Limit is 10 min / 100 MB':source==='mic'?'Mic unavailable · check site permissions':'Cannot read audio · try a WAV file');
  }
}
for(const name of ['mic','saved','upload']) $(name).onclick=()=>{
  source=name;
  for(const k of ['mic','saved','upload']) $(k).setAttribute('aria-pressed',k===name);
  $('sample').hidden=name!=='saved'; $('file').hidden=name!=='upload';
  $('agreement').hidden=name!=='mic'; $('info').hidden=name!=='mic'; $('file').value=''; reset();
};
for(const k of ['sample','file']) $(k).onchange=()=>reset();
$('longer').onchange=()=>{
  $('info').textContent='Live preview · '+chunk()/rate+' s phrases';
  reset(!!url);
};
for(const k of ['a','b','compare']) $(k).onchange=()=>reset(!!url);
for(const k of ['a','b']) $('copy'+k).onclick=async()=>{
  try {
    await navigator.clipboard.writeText([...$('out'+k).querySelectorAll('.speech')].map(el=>el.textContent).join(' '));
    $('copy'+k).textContent='Copied';setTimeout(()=>$('copy'+k).textContent='Copy',1500);
  } catch {message('Select the text to copy manually');}
};
$('clear').onclick=()=>{reset();$('file').value='';};
$('go').onclick=()=>start();
$('again').onclick=()=>start(true);
window.addEventListener('pagehide',()=>reset());
reset();

// References stay in the page. Count Unicode code points, including vowel marks.
function distance(ref, hyp) {
  const row = Array.from({length:hyp.length+1}, (_,i)=>i);
  for (let i=0; i<ref.length; i++) {
    let diagonal=row[0];
    row[0]=i+1;
    for (let j=1; j<=hyp.length; j++) {
      const above=row[j];
      row[j]=Math.min(above+1,row[j-1]+1,diagonal+Number(ref[i]!==hyp[j-1]));
      diagonal=above;
    }
  }
  return row[hyp.length];
}
function score() {
  const normalize = text=>text.normalize('NFC').toLowerCase().match(/[\p{L}\p{N}\p{M}\u200c\u200d]+/gu)||[];
  const ref=normalize($('reference').value);
  const output=$('scores');
  output.textContent='';
  if (busy || !ref.length || !url || errors) return;
  const chars=Array.from(ref.join(''));
  const rate=(a,b)=>(100*distance(a,b)/a.length).toFixed(1)+'%';
  for(const k of $('compare').checked?['a','b']:['a']) {
    if (!$('out'+k).children.length) continue;
    const hyp=normalize([...$('out'+k).querySelectorAll('.speech')].map(el=>el.textContent).join(' '));
    const label=$(k).selectedOptions[0].textContent;
    const h=Array.from(hyp.join(''));
    output.textContent+=label+'  ·  '+(h.length>6000?'Use a shorter take':rate(ref,hyp)+' word error  ·  '+rate(chars,h)+' character error')+'\n';
  }
}
$('reference').addEventListener('input',score);
