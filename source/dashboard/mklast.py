# lp.html -> last.html: the last 10 minutes of the year: beeps, the flashing clock panel, and the start of the celebration (celebrate.html). Runs last, after mklp.py
import re,hashlib
s=open('lp.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- last 10 minutes: the clock panel changes color with every beep. Three slow pulses, under three a second ---- */
.count .fx{position:absolute;z-index:0;inset:0;border-radius:inherit;opacity:0;pointer-events:none;background:radial-gradient(circle at 50% 60%,#ff9a1f,#e85a00);box-shadow:0 0 calc(50*var(--u)) calc(8*var(--u)) #ff8a1a}
.count .fx.last{background:radial-gradient(circle at 50% 60%,#ff3d5a,#c4001f);box-shadow:0 0 calc(60*var(--u)) calc(12*var(--u)) #ff2f48}
.count{position:relative}.count>:is(p,strong,.fl){position:relative;z-index:1}
#show{position:fixed;z-index:50;inset:0;width:100%;height:100%;border:0;opacity:0;pointer-events:none;transition:opacity .5s}#show.on{opacity:1;pointer-events:auto}
#stop{position:fixed;z-index:51;top:1.5vmin;right:1.5vmin;height:44px;padding:0 18px;border-radius:22px;background:#0a1238e6;border:2px solid #c9a8ff;color:#fff;font:600 18px 'Red Hat Display',sans-serif;cursor:pointer}#stop[hidden]{display:none}
.covered .screen{visibility:hidden}
'''+s[i:]
sub('<section class="tile count">','<section class="tile count"><i class="fx" id="fx"></i>')
sub('<button id="sch" aria-pressed="true">Show chat</button>','<button id="sch" aria-pressed="true">Show chat</button><button id="snd" aria-pressed="true">Clock sound</button>')
sub('<h4>Kickoff</h4>','<h4>Event</h4>')
TRY=False # True brings "Try last minute" back into the menu, which plays the last minute and the midnight show on that screen. The real one starts by itself either way
sub('Launch page</a></div>','Launch page</a>'+('<button id="reh">Try last minute</button>' if TRY else '')+'</div>')
sub('<div class="toast" id="toast" role="status"></div>','<div class="toast" id="toast" role="status"></div><button id="stop" hidden>Stop the preview</button>')
sub("['Live chat',...(c==='Live'","['Clock sound',...soundState()],['Live chat',...(c==='Live'")
sub("else if(b.id==='demo'){","else if(b.id==='snd'){SOUND.on=!SOUND.on;b.setAttribute('aria-pressed',SOUND.on);try{localStorage.setItem('nye_sound',SOUND.on?'1':'0')}catch{}if(SOUND.on)beep()}else if(b.id==='reh')rehearse();else if(b.id==='demo'){")
i=s.index("function tick(){");j=s.index("\n",i)
line=s[i:j]
def l(a,b):
    global line
    assert line.count(a)==1,(line.count(a),a);line=line.replace(a,b)
l("Math.max(0,Math.floor((MIDNIGHT-Date.now())/1000))","Math.max(0,Math.ceil((MIDNIGHT-now())/1000))") # rounded up, so 2027 comes at midnight and not a second before
l(":'Tonight':''",":ahead?'Preview':'Tonight':''")
l("shine();status();","shine();status();lastMinutes(x);")
s=s[:i]+"""/* ============ LAST 10 MINUTES ============
   December 31: a beep and three color pulses of the clock panel at 11:50 PM and every minute to 11:59, then every 10 seconds
   (11:59:10 to 11:59:50). At 11:59:50 the celebration, SHOW in the same folder, takes over with the last 10 seconds.
   It is loaded LOAD seconds before midnight and shown only once it reports ready; without it this clock goes on to 2027.
   It also holds the crowd that shouts the last ten numbers and the music from midnight on. The crowd is heard gathering two seconds before the show, still behind this page. The sound button silences it too.
   Browsers allow sound only after a click or key press on the page, so the last 20 minutes ask for one while the sound is blocked. */
const SHOW='celebrate.html',LOAD=280,LATE_JOIN=20;
let ahead=0; /* the preview moves the clock ahead by this much */
const now=()=>Date.now()+ahead,isMark=x=>x>=60&&x<=600&&x%60===0||x>=10&&x<60&&x%10===0;
const SOUND={on:true,ctx:null};try{SOUND.on=localStorage.getItem('nye_sound')!=='0'}catch{}$('#snd').setAttribute('aria-pressed',SOUND.on);
const wakeSound=()=>{try{if(!SOUND.ctx){SOUND.ctx=new AudioContext();SOUND.ctx.onstatechange=()=>{if(SOUND.ctx.state==='running'&&/^Click anywhere/.test($('#toast').textContent))toast('Clock sound is on',2500)}}if(SOUND.ctx.state!=='running')SOUND.ctx.resume().catch(()=>{})}catch{}};
['pointerdown','pointerup','keydown'].forEach(k=>addEventListener(k,wakeSound,true));
const soundState=()=>!SOUND.on?['','Off']:SOUND.ctx?.state==='running'?['ok','Ready']:['bad','Click the page once'];
/* one clear tone; higher in the last minute */
const beep=high=>{if(!SOUND.on)return;wakeSound();const c=SOUND.ctx;if(!c||c.state!=='running')return;const t=c.currentTime+.02,g=c.createGain();g.connect(c.destination);
 g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.5,t+.012);g.gain.setValueAtTime(.5,t+.3);g.gain.exponentialRampToValueAtTime(.001,t+.6);
 [[1,.8],[2,.2]].forEach(([k,v])=>{const o=c.createOscillator(),q=c.createGain();o.frequency.value=(high?1320:880)*k;q.gain.value=v;o.connect(q).connect(g);o.start(t);o.stop(t+.65)});SOUND.last=now()};
const flash=high=>{const e=$('#fx');e.classList.toggle('last',!!high);e.getAnimations().forEach(a=>a.cancel());
 e.animate(noFlip?[{opacity:0},{opacity:1,offset:.2},{opacity:1,offset:.7},{opacity:0}]:[{opacity:0},{opacity:1,offset:.12},{opacity:1,offset:.4},{opacity:.15}],{duration:noFlip?3000:1000,iterations:noFlip?1:3,easing:'ease-out'})};
let left=null,frame=null,ready=false,showing=false,asked=0;
const lastMinutes=x=>{const was=left;left=x;if(booting)return;
 if(was!==null&&was>x&&was-x<4)for(let m=was-1;m>=x;m--)if(isMark(m)){beep(m<60);flash(m<60);break}
 if(!ahead&&SOUND.on&&x>10&&x<=1200&&SOUND.ctx?.state!=='running'){if(Date.now()-asked>15000){asked=Date.now();wakeSound();setTimeout(()=>{if(SOUND.ctx?.state!=='running')toast('Click anywhere to turn on the clock sound',14000)},300)}}
 const gone=(now()-MIDNIGHT)/1000;
 if(showing&&gone>400)return endShow(); /* never stuck on the show */
 if(!frame&&gone>-LOAD&&gone<LATE_JOIN&&!lastMinutes.done)loadShow();
 if(ready&&frame)tellSound(SOUND.on);
 if(ready&&!showing&&gone>=-10&&gone<LATE_JOIN+10){showing=true;menu(false);toast('',0);frame.contentWindow.postMessage({nye:'celebrate',at:gone,zero:MIDNIGHT-ahead},'*');frame.classList.add('on');setTimeout(()=>showing&&document.body.classList.add('covered'),700)}};
const tellSound=on=>{const zero=MIDNIGHT-ahead,k=on+' '+zero;if(frame.told===k)return;frame.told=k;frame.contentWindow.postMessage({nye:'sound',on,zero},'*')};
const loadShow=()=>{frame=document.createElement('iframe');frame.id='show';frame.name='nye-celebrate';frame.title='New Year celebration';frame.allow='autoplay; fullscreen';frame.tabIndex=-1;frame.src=SHOW;document.body.append(frame)};
const endShow=()=>{const f=frame;if(f&&ready)tellSound(false);lastMinutes.done=!ahead;frame=null;ready=showing=false;ahead=0;left=null;$('#stop').hidden=true;$('#fx').getAnimations().forEach(a=>a.cancel());document.body.classList.remove('covered');if(f){f.classList.remove('on');setTimeout(()=>f.remove(),700)}};
addEventListener('message',e=>{if(!frame||e.source!==frame.contentWindow)return;if(e.data==='nye:show-ready')ready=true;else if(e.data?.nye==='celebrated')endShow()});
/* the preview starts at 11:58:50 PM: the 11:59 beep, the 10-second ones, then the celebration */
const rehearse=()=>{const m=MIDNIGHT-Date.now();if(m<13*60000&&m>-6*60000)return toast('No preview now: the real countdown is running.',5000);menu(false);endShow();ahead=MIDNIGHT-70000-Date.now();$('#stop').hidden=false;loadShow();
 setTimeout(()=>{if(ahead&&!ready)toast('celebrate.html did not load. Put it in the same folder as the dashboard.',9000)},30000)};
$('#stop').onclick=endShow;document.body.append($('#stop')); /* outside the screen, which is hidden under the show */
addEventListener('keydown',e=>{if(e.key==='Escape'&&ahead)endShow()});
"""+line+s[j:]
sub("(m<120000&&m>-120000)","ahead!==0||showing||(m<15*60000&&m>-6*60000)")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('last.html','w').write(s);print(len(s))
