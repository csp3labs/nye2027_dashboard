# the panels load one by one when the page opens: live.html -> load.html
import hashlib,re
s=open('live.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('</style></head>')
s=s[:i]+'''/* ---- opening: every panel shows a loading bar, then opens. The cards lie behind the panels, which stay clipped away until their turn ---- */
.boot>.tile:not(.drawer),.boot .ch{clip-path:inset(50%)}
.cards{display:none}.boot>.cards{display:block;position:absolute;inset:0;pointer-events:none}
.card{position:absolute;display:grid;grid-template-columns:minmax(0,1fr);align-content:center;gap:calc(12*var(--u));padding:0 calc(18*var(--u));overflow:hidden;border:max(1px,calc(2*var(--u))) solid #24408f;border-radius:calc(26*var(--u));background:#080e27;opacity:.4;transition:opacity .25s,border-color .25s}
.card p{display:flex;justify-content:space-between;gap:calc(12*var(--u));font-size:calc(28*var(--u));font-weight:700;line-height:1;white-space:nowrap;opacity:0}
.card i{display:block;height:calc(8*var(--u));border-radius:calc(4*var(--u));background:#1b2a5c;overflow:hidden}
.card i::before{content:"";display:block;height:100%;border-radius:inherit;background:linear-gradient(90deg,var(--blue),#a46bff);transform:translateX(calc(-100% + var(--p,0%)))}
.card.on{opacity:1;border-color:#6d8dff}.card.on p{opacity:1}.card.done{opacity:0}
.card.big{justify-items:center;gap:calc(18*var(--u))}.card.big>*{width:46%}.card.big p{font-size:calc(42*var(--u))}
'''+s[i:]
# set before the first panel is drawn, so nothing flashes; not after a refresh to a new version
sub('<div class="screen" id="screen">','''<div class="screen" id="screen"><script>try{let b=null;try{b=sessionStorage.getItem('nye_view')}catch{}if(!b&&!/^#(blocks|menu)$/.test(location.hash)&&!matchMedia('(prefers-reduced-motion:reduce)').matches)document.getElementById('screen').classList.add('boot')}catch{}</script>''')
sub("auto(BACK.auto!==false);","open();")
sub("areas();draw();setInterval(tick,1000);","""/* ============ OPENING ============
   The panels load one after the other in this order: selector, name on the card, loading time in ms, how it opens.
   The bars are for show: nothing is really being fetched. NEXT is how far through one panel's bar the next one starts.
   A click or a key skips to the end. After a refresh to a new version the page opens at once. */
const PANELS=[['.menu','Menu',500,'right'],['.count','Countdown',600,'right'],['.map','Map',1000,'round'],['.main','Speed test results',1500,'doors'],
 ['.ch:nth-child(1)','Download',600,'up'],['.ch:nth-child(2)','Upload',600,'up'],['.ch:nth-child(3)','RTT',600,'up'],['.ch:nth-child(4)','Download today',600,'up'],
 ['.video','Video feed',800,'shutter'],['.chat','Live chat',900,'down'],['.tick','Latest results',800,'left']],NEXT=.8;
const WAYS={right:'inset(0 100% 0 0)',left:'inset(0 0 0 100%)',up:'inset(100% 0 0 0)',down:'inset(0 0 100% 0)',doors:'inset(0 50%)',shutter:'inset(50% 0)',round:'circle(0% at 50% 45%)'};
let booting=false;
const open=()=>{
 const scr=$('#screen'),go=()=>auto(BACK.auto!==false);if(!scr.classList.contains('boot')||mob()){scr.classList.remove('boot');return go()}
 booting=true;const box=scr.getBoundingClientRect(),layer=document.createElement('div'),moves=[];layer.className='cards';scr.prepend(layer);
 let at=0;const list=PANELS.map(([sel,name,time,way])=>{const el=$(sel),r=el.getBoundingClientRect(),c=document.createElement('div');c.className='card'+(sel==='.main'?' big':'');
  c.style.cssText=`left:${(r.left-box.left)/box.width*100}%;top:${(r.top-box.top)/box.height*100}%;width:${r.width/box.width*100}%;height:${r.height/box.height*100}%`;c.innerHTML=`<p><span>${name}</span>${sel==='.main'||sel==='.tick'?'<b></b>':''}</p><i></i>`;layer.append(c);
  const o={el,c,time,way,at,num:c.querySelector('b')};at+=time*NEXT;return o});
 let t0=0,over=false;
 const end=()=>{if(over)return;over=true;booting=false;scr.classList.remove('boot');moves.forEach(m=>m.cancel());layer.remove();['pointerdown','keydown'].forEach(k=>removeEventListener(k,end,true));go()};
 const reveal=o=>{o.open=true;o.c.classList.add('done');const full=o.way==='round'?'circle(75% at 50% 45%)':'inset(0 0)';
  moves.push(o.el.animate([{clipPath:WAYS[o.way],opacity:.3},{opacity:1,offset:.6},{clipPath:full,opacity:1}],{duration:650,easing:'cubic-bezier(.5,0,.15,1)',fill:'both'}))};
 const step=now=>{if(over)return;t0||=now;const t=now-t0;
  for(const o of list){if(o.open||t<o.at)continue;const k=Math.min(1,(t-o.at)/o.time),p=Math.round(100*(k<.45?k*1.5:k<.65?.675+(k-.45)*.3:.735+(k-.65)*.757));o.c.classList.add('on');o.c.style.setProperty('--p',p+'%');if(o.num)o.num.textContent=p+'%';if(k===1)reveal(o)}
  if(list.every(o=>o.open)&&moves.every(m=>m.playState==='finished'))return end();requestAnimationFrame(step)};
 const start=()=>{['pointerdown','keydown'].forEach(k=>addEventListener(k,end,true));requestAnimationFrame(step)};
 /* inside the kickoff page (it names its frame nye-launch): wait for its message, sent when it splits open. Messages work on any host, also where this page can't look into that one */
 if(self===top||window.name!=='nye-launch')return start();
 let told=false;addEventListener('message',e=>{if(e.source===parent&&e.data?.nye==='open'&&!told){told=true;setTimeout(start,e.data.after||0)}});parent.postMessage('nye:ready','*')
};
areas();draw();setInterval(tick,1000);""")
# a refresh while the panels are still loading, or behind the kickoff page, starts the opening again
sub("try{sessionStorage.setItem('nye_view',","try{if(!booting)sessionStorage.setItem('nye_view',")
b=re.search(r"const BUILD='([^']+)'",s)[1]
s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('load.html','w').write(s);print(len(s))
