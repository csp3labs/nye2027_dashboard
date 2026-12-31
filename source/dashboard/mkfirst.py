# axis.html -> first.html: from midnight on, all of January 1 (Manila time), whoever opens the dashboard sees the celebration first, and the menu can play it at any time. Runs last, after mkaxis.py
import re,hashlib
s=open('axis.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- the celebration on its own: a cover while it loads, Skip, and a button for the sound while the browser holds it back ---- */
#hny{position:fixed;z-index:49;inset:0;display:none;place-content:center;justify-items:center;gap:2vmin;padding:24px;text-align:center;color:#fff;background:radial-gradient(90% 80% at 50% 60%,#2a1470,#04050f 75%);font-family:'Red Hat Display',sans-serif}
.first #hny{display:grid}#hny b{font-size:clamp(34px,8vmin,130px);font-weight:900;line-height:1.05;letter-spacing:-.02em}#hny span{font-size:clamp(17px,2.6vmin,40px);font-weight:500;color:#d9ceff}
#stop.skip,#hear{position:fixed;z-index:51;top:max(1.5vmin,env(safe-area-inset-top));bottom:auto;left:auto;right:max(1.5vmin,env(safe-area-inset-right));height:44px;padding:0 20px;border-radius:22px;background:#0a1238b8;border:1.5px solid #ffffff73;color:#fff;font:600 17px 'Red Hat Display',sans-serif;cursor:pointer}
#hear{right:auto;left:max(1.5vmin,env(safe-area-inset-left))}#hear[hidden],#cp[hidden]{display:none}
'''+s[i:]
# ---- decided before the first picture, so that the dashboard does not show for a moment
sub('</style></head><body>','''</style></head><body><div id="hny" role="status"><b>Happy New Year 2027!</b><span>The celebration is starting</span></div><button id="hear" hidden>Turn on the sound</button><script>
/* CELEBRATION FIRST: from midnight to the end of January 1, Manila time. Not for a screen that has just refreshed itself (its address has a fresh ?v=), not inside the launch page, and once per tab */
try{const n=Date.now(),v=+new URLSearchParams(location.search).get('v');let seen=null,back=null;try{seen=sessionStorage.getItem('nye_first');back=sessionStorage.getItem('nye_view')}catch{}
if(n>=Date.parse('2027-01-01T00:00:00+08:00')&&n<Date.parse('2027-01-02T00:00:00+08:00')&&!seen&&!back&&!(Math.abs(n-v)<120000)&&!location.hash&&!(self!==top&&window.name==='nye-launch'))document.body.classList.add('first','covered')}catch{}
</script>''')
sub('<a id="lp" href="launch.html">Launch page</a>','<a id="lp" href="launch.html">Launch page</a><a id="cp" href="celebrate.html" hidden>Celebration page</a>')
# ---- playing it
sub("const lastMinutes=x=>{const was=left;left=x;if(booting)return;","const lastMinutes=x=>{const was=left;left=x;if(booting||solo)return;")
sub("lastMinutes.done=!ahead;frame=null;","lastMinutes.done=!ahead&&(!solo||now()>MIDNIGHT);endSolo();frame=null;")
sub("/* the preview starts at 11:58:50 PM","""/* the celebration outside its hour: on a first visit on January 1 and from the menu. from: seconds from midnight at which it starts. In the first moments of the year it joins the real one.
   Whatever goes wrong (no file, no 3D graphics, a slow line), the dashboard comes after FIRST_WAIT ms; Skip and Esc bring it at once */
const FIRST_WAIT=25000;let solo=null;
const endSolo=()=>{if(now()>MIDNIGHT)try{sessionStorage.setItem('nye_first','1')}catch{}if(!solo)return;clearTimeout(solo.stuck);clearInterval(solo.look);solo=null;document.body.classList.remove('first');$('#hear').hidden=true;setTimeout(()=>{$('#stop').classList.remove('skip');$('#stop').textContent='Stop the preview'},0)};
const playShow=from=>{if(solo||showing)return;if(frame)endShow();menu(false);toast('',0);solo={from};document.body.classList.add('first','covered');const b=$('#stop');b.classList.add('skip');b.textContent='Skip';b.hidden=false;loadShow();solo.stuck=setTimeout(endShow,FIRST_WAIT)};
const startSolo=()=>{const g=(Date.now()-MIDNIGHT)/1000,real=g>=0&&g<LATE_JOIN+10,at=real?g:solo.from,w=frame.contentWindow;showing=true;clearTimeout(solo.stuck);solo.stuck=setTimeout(endShow,(165-at)*1000);
 w.postMessage({nye:'sound',on:SOUND.on},'*');w.postMessage({nye:'celebrate',at,zero:real?MIDNIGHT:Date.now()-at*1000},'*');frame.classList.add('on');
 let quiet=0;solo.look=setInterval(()=>{let q=false;try{q=SOUND.on&&w.NYE.sound().loaded&&w.NYE.sound().state==='paused'}catch{}quiet=q?quiet+1:0;$('#hear').hidden=quiet<3},500)};
$('#hear').onclick=()=>{$('#hear').hidden=true;wakeSound()};document.body.append($('#hear'),$('#hny'));
/* the preview starts at 11:58:50 PM""")
sub("if(e.data==='nye:show-ready'){ready=true;","if(e.data==='nye:show-ready'){ready=true;if(solo)return startSolo();")
sub("frame.classList.add('open');$('#stop').hidden=true;","document.body.classList.remove('first');$('#hear').hidden=true;frame.classList.add('open');$('#stop').hidden=true;")
sub("if(e.key==='Escape'&&ahead)endShow()","if(e.key==='Escape'&&(ahead||solo))endShow()")
sub("/* ============ EXPORT ============ */","""/* the celebration plays over the dashboard and splits open onto it, as at midnight. Opened in a new tab, the link shows celebrate.html by itself */
/* the button is there from midnight on, also on a screen that is already open */
const celebrationButton=()=>{$('#cp').hidden=Date.now()<MIDNIGHT};celebrationButton();setInterval(celebrationButton,1000);
$('#cp').onclick=e=>{if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();const m=MIDNIGHT-Date.now();if(m<13*60000&&m>-160000)return toast('Not now: the real countdown is running.',5000);playShow(-10)};
/* ============ EXPORT ============ */""")
sub("open();if(DEMO)","if(document.body.classList.contains('first'))playShow(0);open();if(DEMO)")
sub("ahead!==0||showing||(m<15*60000","ahead!==0||showing||solo||(m<15*60000")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('first.html','w').write(s);print(len(s))
