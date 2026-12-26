# working live chat, ported from the ASEAN 2026 dashboard v1.56: qr.html -> chat.html
s=open('qr.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
css='''
/* ---- working live chat ---- */
.chat{min-height:0}.chat h3{display:flex;align-items:baseline;justify-content:space-between;gap:calc(10*var(--u))}.cts{font-size:calc(24*var(--u));font-weight:500;color:var(--soft);white-space:nowrap}.cts::before{content:"";display:inline-block;width:.55em;height:.55em;border-radius:50%;margin-right:.4em;background:#8fa3d8}.cts.live::before{background:#2fdc8b}.cts.bad::before{background:#ff5d73}
.msgs{display:block;flex:1 1 0;overflow-y:auto;overscroll-behavior:contain;scrollbar-width:none;margin:0;padding:0;list-style:none;-webkit-mask:linear-gradient(transparent,#000 calc(16*var(--u)));mask:linear-gradient(transparent,#000 calc(16*var(--u)));padding-top:calc(10*var(--u))}.msgs::-webkit-scrollbar{display:none}
.msgs li{padding:calc(8*var(--u)) calc(14*var(--u)) calc(10*var(--u));line-height:1.2;overflow-wrap:anywhere}.msgs li+li{margin-top:calc(10*var(--u))}.msgs .none{background:none;text-align:center;color:var(--soft)}
.cmh{display:flex;align-items:center;gap:calc(8*var(--u));font-size:calc(25*var(--u));color:var(--soft)}.msgs .cmh b{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:inherit}
.chat button{font:inherit;color:inherit;cursor:pointer;line-height:1}.rxa{border:0;background:none;padding:calc(4*var(--u));display:grid}.rxa svg{width:calc(28*var(--u));height:calc(28*var(--u));display:block}
.rxr{display:flex;flex-wrap:wrap;gap:calc(6*var(--u));margin-top:calc(6*var(--u))}.rxr button{display:flex;align-items:center;gap:calc(6*var(--u));padding:calc(5*var(--u)) calc(11*var(--u));border-radius:calc(20*var(--u));border:calc(2*var(--u)) solid rgba(140,175,255,.45);background:rgba(9,16,52,.6);font-size:calc(24*var(--u))}.rxr button.me{background:#6a2fe0;border-color:#c9a8ff}.rxr i{font-style:normal;font-weight:700}
.rxp{display:flex;justify-content:space-between;margin-top:calc(8*var(--u));padding:calc(4*var(--u)) calc(6*var(--u));border-radius:calc(26*var(--u));background:#0b1440;box-shadow:inset 0 0 0 calc(2*var(--u)) #4f83f5}.rxp button{border:0;background:none;padding:calc(6*var(--u));font-size:calc(30*var(--u))}
.cme1{display:block;font-size:calc(44*var(--u));line-height:1.15}.cmi{display:block;max-width:100%;max-height:calc(190*var(--u));margin-top:calc(6*var(--u));border-radius:calc(10*var(--u));object-fit:contain}
.qrx{flex:none;display:flex;gap:calc(8*var(--u));margin-top:calc(12*var(--u))}.qrx button{flex:1;display:grid;place-items:center;padding:calc(7*var(--u)) 0;font-size:calc(30*var(--u));border-radius:calc(14*var(--u));border:0;background:rgba(110,150,255,.15);transition:transform .15s}.qrx button.pop,.qrx button:active{transform:scale(1.22)}
.ctf{flex:none;margin-top:calc(10*var(--u));display:grid;grid-template-columns:minmax(0,1fr) auto;gap:calc(8*var(--u))}.ctf input{font:inherit;font-size:calc(28*var(--u));color:#fff;min-width:0;height:calc(58*var(--u));box-sizing:border-box;padding:0 calc(20*var(--u));border-radius:calc(29*var(--u));border:calc(2*var(--u)) solid var(--blue);background:rgba(8,14,46,.7)}.ctf input::placeholder{color:var(--soft);opacity:1}
.ctf #ctn{grid-column:1/-1;display:none}.ctf:focus-within #ctn,.ctf.open #ctn{display:block}.ctf #ctg{padding:0 calc(20*var(--u));height:calc(58*var(--u));border-radius:calc(29*var(--u));border:0;background:#6a2fe0;font-size:calc(28*var(--u));font-weight:700}
.chat :is(button,input):focus-visible{outline:calc(3*var(--u)) solid #fff;outline-offset:calc(2*var(--u))}
.chat.off :is(.msgs,.qrx,.ctf,.cts){display:none}
#fxl{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:60}.fxe{position:absolute;line-height:1;will-change:transform,opacity;filter:drop-shadow(0 2px 4px rgba(0,0,0,.35))}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
sub('<h3>Live chat</h3>','<h3>Live chat<span class="cts" id="cts" role="status"></span></h3>')
sub('<div class="say">Type a message</div>','<div class="qrx" id="qrx" aria-label="Quick reactions"></div><div class="ctf" id="ctf"><input id="ctn" maxlength="30" placeholder="Your name" aria-label="Your name" autocomplete="nickname"><input id="ctt" maxlength="300" placeholder="Type a message" aria-label="Type a message" autocomplete="off" enterkeyhint="send"><button type="button" id="ctg">Send</button></div>')
sub('<button id="full"','<button id="sch" aria-pressed="true">Show chat</button><button id="full"')
i=s.index("$('#msgs').innerHTML=");j=s.index('\n',i);s=s[:i]+s[j:]
i=s.index("/* older messages leave as a whole");j=s.index("setTimeout(fitChat,300));",i)+len("setTimeout(fitChat,300));");s=s[:i]+s[j:]
sub("document.addEventListener('keydown',e=>{if(","document.addEventListener('keydown',e=>{if(/^(INPUT|TEXTAREA)$/.test(e.target.tagName))return;if(")
js=r'''
/* ============ LIVE CHAT, same as the ASEAN 2026 dashboard ============
   CHAT_SHEET: the Google Sheet of the chat (its link or its id), shared as "Anyone with the link: Viewer".
   - tab Config, two columns: form = the pre-filled link of the Google Form, filled with the words name and comment;
     optional: formtab (name of the responses tab), media (off, or any), mediahosts (more picture sites)
   - tab Form Responses 1, made by the form: Timestamp, Name, Comment. Any text in column D hides that message.
   While CHAT_SHEET is empty, messages stay on this device. */
const CHAT_SHEET='';
{const LIVE=(CHAT_SHEET.match(/\/d\/([\w-]+)/)||[,CHAT_SHEET])[1],esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),keep=(k,v)=>{try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch{return null}};
const csv=t=>{const o=[];let r=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}else if(c==='"')q=true;else if(c===','){r.push(f);f=''}else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;r.push(f);o.push(r);r=[];f=''}else f+=c}if(f||r.length){r.push(f);o.push(r)}return o};
const gviz=(tab,out)=>`https://docs.google.com/spreadsheets/d/${LIVE}/gviz/tq?tqx=out:${out}&sheet=${encodeURIComponent(tab)}&_=${Date.now()}`;
/* second way in, for a page opened as a file: the sheet answers as a script */
const jsonp=tab=>new Promise((ok,no)=>{const cb='gs'+Date.now()+Math.floor(Math.random()*1e4),el=document.createElement('script'),end=e=>{clearTimeout(t);el.remove();delete window[cb];if(e)no(e)},t=setTimeout(()=>end(new Error('timed out')),15000);window[cb]=d=>{if(!d||d.status!=='ok')return end(new Error('not shared'));end();ok([d.table.cols.map(c=>c.label||c.id),...d.table.rows.map(r=>r.c.map(c=>c?String(c.f??c.v??''):''))])};el.onerror=()=>end(new Error('blocked'));el.src=gviz(tab,'json;responseHandler:'+cb);document.head.append(el)});
const sheet=async tab=>{try{const r=await fetch(gviz(tab,'csv'),{cache:'no-store'}),t=await r.text();if(!r.ok||/^\s*</.test(t))throw new Error('not shared');return csv(t)}catch{return jsonp(tab)}};
const CFG={form:'',tab:'',media:'',hosts:''};
const readCfg=async()=>{const a=await sheet('Config'),g=re=>((a.find(r=>re.test((r[0]||'').trim()))||[])[1]||'').trim();CFG.form=g(/^(form|comment form|chat form)$/i);CFG.tab=g(/^(formtab|form tab|comment tab)$/i);CFG.media=g(/^media$/i).toLowerCase();CFG.hosts=g(/^media ?hosts$/i).toLowerCase()};
const FM=()=>{try{if(!/^https:\/\/docs\.google\.com\/forms\//i.test(CFG.form))return null;const w=new URL(CFG.form),e=[...w.searchParams].filter(x=>x[0].startsWith('entry.')),nm=(e.find(x=>/^name$/i.test(x[1]))||e[0]||[])[0],tx=(e.find(x=>/^(comment|text|message)$/i.test(x[1]))||e[1]||[])[0];return nm&&tx&&nm!==tx?{post:w.origin+w.pathname.replace(/\/viewform.*$/,'')+'/formResponse',nm,tx}:null}catch{return null}};
const fmSend=(n,t)=>{const m=FM();return fetch(m.post,{method:'POST',mode:'no-cors',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams([[m.nm,n],[m.tx,t]]).toString()})};
/* reactions are rows named rx: which message, which emoji, plus or minus one */
const fmLoad=async()=>{const L=[],X={};for(const r of(await sheet(CFG.tab||'Form Responses 1')).slice(1)){const[ts,name,text,hide]=[0,1,2,3].map(i=>(r[i]||'').trim());if(!ts||!text||hide)continue;const m=text.match(/^⟦rx⟧(.+?)\|(.+?)\|(-?1)$/);if(m){const q=X[m[1]]=X[m[1]]||{};q[m[2]]=(q[m[2]]||0)+ +m[3];continue}const t=ts.match(/(\d{1,2}):(\d{2})/);L.push({id:ts,name,text,when:t?pad(+t[1])+':'+t[2]:''})}for(const m of L)m.rx=Object.fromEntries(Object.entries(X[m.id]||{}).filter(q=>q[1]>0));return L.slice(-50)};
const RX=['👍','❤️','😂','👏','🎉','😮'],msgs=$('#msgs'),who=$('#ctn'),txt=$('#ctt');who.value=keep('nye_name')||'';
let chat=LIVE?[]:CHAT.map(([name,text])=>({name,text,when:''})),seen=null,sentAt=0,last='',touched=0,sig='',openRx='',busy=false,mine={},local={};try{mine=JSON.parse(keep('nye_rx')||'{}')||{}}catch{}
const ckey=m=>m.id||'t'+[...(m.name+'|'+m.text+'|'+m.when)].reduce((h,c)=>(h*31+c.charCodeAt(0))|0,7),state=(t,c)=>{const e=$('#cts');if(e.textContent!==t)e.textContent=t;e.className='cts '+(c||'')};
/* links to pictures and GIFs show as pictures */
const picture=l=>{try{if(/^(off|no|0|false|none)$/.test(CFG.media))return'';const x=new URL(l),h=x.hostname.toLowerCase().replace(/^www\./,''),ok=d=>h===d||h.endsWith('.'+d);if(x.protocol!=='https:')return'';if(h==='giphy.com'&&/^\/(gifs|stickers|embed)\//i.test(x.pathname)){const id=x.pathname.split('/').filter(Boolean).pop().split('-').pop();return/^[A-Za-z0-9]{5,}$/.test(id)?`https://media.giphy.com/media/${id}/giphy.gif`:''}return/\.(gif|png|jpe?g|webp)$/i.test(x.pathname)&&(CFG.media==='any'||['giphy.com','tenor.com','imgur.com',...CFG.hosts.split(/[\s,;]+/).filter(Boolean)].some(ok))?x.href:''}catch{return''}};
const EMO=/^\s*(\p{Extended_Pictographic}(?:\uFE0F|\u200D\p{Extended_Pictographic})*)\s*(?:[×x]\s*(\d{1,3}))?\s*$/u,burstOf=t=>{const m=EMO.exec(t||'');return m?{e:m[1],n:+(m[2]||1)}:null};
const body=t=>{if(burstOf(t))return`<span class="cme1">${esc(t)}</span>`;const l=(t.match(/https:\/\/[^\s<>"']+/i)||[''])[0],src=l&&picture(l);if(!src)return esc(t);const rest=t.replace(l,'').trim();return(rest?esc(rest):'')+`<img class="cmi" src="${esc(src)}" alt="Picture" loading="lazy" referrerpolicy="no-referrer" data-u="${esc(l)}">`};
/* emoji rise over the phones, never over the chat */
const fxl=document.body.appendChild(Object.assign(document.createElement('div'),{id:'fxl'}));
const float=e=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches||fxl.childElementCount>70)return;const r=$('.main').getBoundingClientRect(),z=r.height*.075*(.8+Math.random()*.6),el=document.createElement('span'),h=r.height*(.55+Math.random()*.35),dx=(Math.random()-.5)*r.width*.12;el.className='fxe';el.textContent=e;el.style.cssText=`left:${r.left+r.width*(.1+Math.random()*.75)}px;top:${r.bottom-z*1.3}px;font-size:${z}px`;fxl.append(el);
 el.animate([{transform:'translate(0,0) scale(.4)',opacity:0},{transform:`translate(${dx*.3}px,${-h*.15}px) scale(1)`,opacity:1,offset:.12},{transform:`translate(${-dx*.5}px,${-h*.55}px) scale(1.15)`,opacity:.95,offset:.55},{transform:`translate(${dx}px,${-h}px) scale(1.3)`,opacity:0}],{duration:2600+Math.random()*1600,easing:'cubic-bezier(.2,.6,.3,1)'}).onfinish=()=>el.remove()};
const burst=(e,n)=>{for(let i=0;i<Math.min(n,12);i++)setTimeout(float,i*(70+Math.random()*90),e)};
const toEnd=()=>{msgs.scrollTop=msgs.scrollHeight};
function showChat(){const end=msgs.scrollTop+msgs.clientHeight>=msgs.scrollHeight-10,at=msgs.scrollTop,now=chat.length+'|'+(chat.length?ckey(chat[chat.length-1]):''),fresh=now!==last;last=now;
 msgs.innerHTML=chat.length?chat.map((m,i)=>{const id=ckey(m),rx=m.id?m.rx||{}:local[id]||{},my=mine[id]||[],chips=RX.filter(e=>rx[e]>0).map(e=>`<button type="button" class="${my.includes(e)?'me':''}" data-i="${i}" data-e="${e}" aria-label="${e} ${rx[e]}">${e}<i>${rx[e]}</i></button>`).join('');
  return`<li><div class="cmh"><b>${esc(m.name||'Guest')}</b><span>${esc(m.when)}</span><button type="button" class="rxa" data-add="${esc(id)}" aria-label="Add a reaction"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="13" r="8.500"/><path d="M7.500 15.500c1.800 2.600 5.200 2.600 7 0M8.500 10.500v.6M13.500 10.500v.6M20 1.500v6M17 4.500h6"/></svg></button></div>${body(m.text)}${chips?`<div class="rxr">${chips}</div>`:''}${openRx===id?`<div class="rxp">${RX.map(e=>`<button type="button" data-i="${i}" data-e="${e}">${e}</button>`).join('')}</div>`:''}</li>`}).join(''):'<li class="none">No messages yet</li>';
 if(end||(fresh&&Date.now()-touched>15000)){toEnd();requestAnimationFrame(toEnd)}else msgs.scrollTop=at}
msgs.addEventListener('load',()=>{if(Date.now()-touched>15000)toEnd()},true);
msgs.addEventListener('error',e=>{if(e.target.dataset.u)e.target.replaceWith(document.createTextNode(e.target.dataset.u))},true);
for(const t of['wheel','touchmove','pointerdown'])msgs.addEventListener(t,()=>{touched=Date.now()},{passive:true});
msgs.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.add){openRx=openRx===b.dataset.add?'':b.dataset.add;showChat();const p=msgs.querySelector('.rxp');if(p)p.scrollIntoView({block:'nearest'});return}
 const m=chat[+b.dataset.i],em=b.dataset.e;if(!m||!em)return;const k=ckey(m),my=mine[k]=mine[k]||[],on=my.includes(em),d=on?-1:1;if(on)my.splice(my.indexOf(em),1);else my.push(em);keep('nye_rx',JSON.stringify(mine));
 const rx=m.id?(m.rx=m.rx||{}):(local[k]=local[k]||{});rx[em]=Math.max(0,(rx[em]||0)+d);openRx='';showChat();if(m.id&&FM())fmSend('rx','⟦rx⟧'+m.id+'|'+em+'|'+d).then(()=>setTimeout(loadChat,2500)).catch(()=>{})});
async function loadChat(){if(document.hidden||busy)return;if(!LIVE)return state('This device only');busy=true;try{if(!FM()){await readCfg();if(!FM())return state('No form link','bad')}
  const L=await fmLoad(),g=JSON.stringify(L);if(g!==sig){sig=g;chat=L;showChat()}
  if(seen)for(const m of L){const k=ckey(m);if(seen.has(k))continue;seen.add(k);const b=burstOf(m.text);if(b&&!(Date.now()-sentAt<20000&&m.name===(who.value.trim()||'Guest')))burst(b.e,b.n)}else seen=new Set(L.map(ckey));state('Live','live')}catch{state('Reconnecting','bad')}finally{busy=false}}
async function post(t){const n=who.value.trim().slice(0,30)||'Guest';t=(t||'').trim().slice(0,300);if(!t)return;keep('nye_name',n==='Guest'?'':n);const d=new Date();chat.push({name:n,text:t,when:pad(d.getHours())+':'+pad(d.getMinutes())});touched=0;showChat();
 if(!LIVE)return;if(!FM())return state('Not sent','bad');try{await fmSend(n,t);setTimeout(loadChat,2500);setTimeout(loadChat,6000)}catch{state('Not sent','bad')}}
const send=()=>{const t=txt.value;if(!t.trim())return;txt.value='';post(t)};
$('#ctg').onclick=()=>{send();txt.focus()};txt.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();send()}};who.onkeydown=e=>{if(e.key==='Enter')txt.focus()};
/* quick emoji: each tap rises at once; taps are sent together as one message */
let taps={},tapT=0;$('#qrx').innerHTML=RX.map(e=>`<button type="button" data-e="${e}" aria-label="Send ${e}">${e}</button>`).join('');
$('#qrx').onclick=e=>{const b=e.target.closest('button');if(!b)return;const em=b.dataset.e;b.classList.add('pop');setTimeout(()=>b.classList.remove('pop'),250);taps[em]=(taps[em]||0)+1;burst(em,taps[em]>4?2:1);clearTimeout(tapT);tapT=setTimeout(()=>{const o=taps;taps={};sentAt=Date.now();for(const k in o)post(o[k]>1?k+'×'+Math.min(o[k],99):k)},1300)};
$('.chat').addEventListener('click',e=>e.stopPropagation());$('#sch').addEventListener('click',()=>{const o=$('.chat').classList.toggle('off');$('#sch').setAttribute('aria-pressed',!o);if(!o)toEnd()});
new ResizeObserver(()=>{if(Date.now()-touched>15000)toEnd()}).observe(msgs);
showChat();loadChat();setInterval(loadChat,3000);if(LIVE)setInterval(()=>readCfg().catch(()=>{}),60000);document.addEventListener('visibilitychange',loadChat);document.fonts.ready.then(toEnd)}
'''
i=s.index("$('#pinm').innerHTML=");j=s.index('\n',i);s=s[:j]+js+s[j:]
open('chat.html','w').write(s);print(len(s))
