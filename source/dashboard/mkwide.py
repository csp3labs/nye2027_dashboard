# mobile.html -> wide.html: a phone held sideways shows the big screen layout over its whole screen, in full screen. Runs last, after mkmobile.py
import re,hashlib
s=open('mobile.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- a phone held sideways: the sheet gets as wide as the screen (--sw, 1920 elsewhere). The panels on the right take a third of the extra width, the middle the rest ---- */
.screen{--ex:calc(var(--sw,1920) - 1920);width:calc(var(--sw,1920)*var(--u))}
html:not(.mob) .screen{--c3:calc((420 + .33*var(--ex))*var(--u));grid-template-columns:calc(360*var(--u)) minmax(0,1fr) var(--c3)}
html:not(.mob) .ph[data-at="-1"]{transform:translateX(calc(-1*(368 + .23*var(--ex))*var(--u)*var(--z))) rotateY(14deg)}html:not(.mob) .ph[data-at="1"]{transform:translateX(calc((368 + .23*var(--ex))*var(--u)*var(--z))) rotateY(-14deg)}
.gofull{position:fixed;z-index:60;left:50%;bottom:18vh;translate:-50% 0;display:flex;align-items:center;gap:10px;padding:13px 22px 14px;border:2px solid #d9c4ff;border-radius:99px;background:#6b35e0;color:#fff;font:700 18px/1 "Red Hat Display",sans-serif;box-shadow:0 6px 30px rgba(5,8,23,.8)}
.gofull[hidden]{display:none}.gofull svg{width:20px;height:20px}
'''+s[i:]
# ---- everything that measured in 1920ths of the sheet ----
sub("let wide1=214,wide2=216;const wideCharts=","const sheet=()=>+getComputedStyle(document.documentElement).getPropertyValue('--sw')||1920; /* width of the sheet in its own units */\nlet wide1=214,wide2=216;const wideCharts=")
sub("$('#screen').getBoundingClientRect().width/1920);if(!HIDE.size||mob()||!W)return;","$('#screen').getBoundingClientRect().width/sheet());if(!HIDE.size&&sheet()===1920||mob()||!W)return;")
sub("u=$('#screen').offsetWidth/1920;","u=$('#screen').offsetWidth/sheet();")
sub("m.offsetHeight/u/706,w/1062)","m.offsetHeight/u/706,w/(1062+.46*(sheet()-1920)))")
sub("(mob()?560:1920)","(mob()?560:sheet())")
sub("${side.length?' '+px(420):''}","${side.length?' var(--c3)':''}")
# the saved picture has the shape of the sheet
sub("body.style.cssText=`--u:${w/1920}px;","body.style.cssText=`--sw:${sheet()};--u:${w/sheet()}px;")
sub("moving=new Map();","moving=new Map(),W=sheet()*2;")
sub('width="3840" height="2160" viewBox','width="${W}" height="2160" viewBox');sub("cv.width=3840","cv.width=W");sub("x.fillRect(0,0,3840,2160)","x.fillRect(0,0,W,2160)")
# ---- the size of the sheet ----
sub("(()=>{const st=document.querySelector('#screen'),h=document.documentElement;let w0=0,mob=false;","""/* A phone held sideways: the sheet is as wide as the phone's screen, up to WIDEST, so nothing is left empty beside it */
const WIDEST=2600,PHONE=PHONE_VIEW&&matchMedia('(pointer:coarse)').matches&&Math.min(screen.width,screen.height)<600;
(()=>{const st=document.querySelector('#screen'),h=document.documentElement;let w0=0,mob=false,sw=1920;""")
sub("const k=Math.min(innerWidth/1920,innerHeight/1080),","const was=sw;sw=PHONE&&!mob&&innerHeight?Math.round(Math.max(1920,Math.min(WIDEST,innerWidth/innerHeight*1080))):1920;if(sw===1920)h.style.removeProperty('--sw');else h.style.setProperty('--sw',sw);if(sw!==was)setTimeout(()=>dispatchEvent(new Event('resize')));\nconst k=Math.min(innerWidth/sw,innerHeight/1080),")
sub("addEventListener('resize',fit);fit()})();","""addEventListener('resize',fit);fit()})();
/* ...and in full screen. Browsers allow that without a tap only at the moment the phone is turned (Chrome and Samsung Internet do); otherwise a button offers it for a while.
   Turned upright again, it leaves full screen, unless full screen was chosen in the menu. Inside the kickoff page this waits until that page has opened */
(()=>{const so=screen.orientation,h=document.documentElement;if(!PHONE||!document.fullscreenEnabled||!so)return;
const b=document.createElement('button');b.className='gofull';b.hidden=true;b.innerHTML='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M2 7V2h5M13 2h5v5M18 13v5h-5M7 18H2v-5"/></svg>Full screen';document.body.append(b);
let free=self===top||window.name!=='nye-launch',mine=false,timer=0;
const side=()=>so.type.startsWith('landscape'),offer=on=>{clearTimeout(timer);b.hidden=!(on&&free&&side()&&!document.fullscreenElement);if(!b.hidden)timer=setTimeout(offer,15000,false)},
enter=()=>h.requestFullscreen({navigationUI:'hide'}).then(()=>{mine=true;offer(false)},()=>offer(true));
so.addEventListener('change',()=>{if(!free)return;if(side()){if(!document.fullscreenElement)enter()}else{offer(false);if(mine&&document.fullscreenElement)document.exitFullscreen().catch(()=>{})}});
document.addEventListener('fullscreenchange',()=>{if(document.fullscreenElement)offer(false);else mine=false});
b.addEventListener('click',enter);
addEventListener('message',e=>{if(!free&&e.source===parent&&e.data?.nye==='open'){setTimeout(()=>{free=true;offer(true)},(e.data.after||0)+1500)}});offer(true)})();""")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('wide.html','w').write(s);print(len(s))
