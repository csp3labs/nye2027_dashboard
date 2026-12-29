# wide.html -> return.html: after the midnight show the dashboard comes back as it does from the launch page: the show splits open (in celebrate.html) and the panels load one by one. Runs after mkwide.py, before mkfront.py
import re,hashlib
s=open('wide.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
sub(".covered .screen{visibility:hidden}",".covered .screen{visibility:hidden}\n#show.open{pointer-events:none}\n/* after midnight the small clock on a phone holds the whole 2027! */\n.mob .count:not(.run) #hms{font-size:calc(52*var(--u));line-height:1}")
# ---- the opening of the panels can play again
sub("const open=()=>{\n const scr=$('#screen'),go=()=>{auto(BACK.auto!==false);live()};","""const open=(again=null)=>{ /* again: after the midnight show, {after: ms to wait, auto: were the places changing by themselves} */
 const scr=$('#screen'),go=()=>{auto(again?again.auto:BACK.auto!==false);live()};if(again){if(booting||mob()||matchMedia('(prefers-reduced-motion:reduce)').matches)return;scr.classList.add('boot')}""")
sub(" if(self===top||window.name!=='nye-launch')return start();"," if(again)return setTimeout(start,again.after);\n if(self===top||window.name!=='nye-launch')return start();")
# ---- the show tells when it splits; from then on this page is behind its light
sub("if(e.data==='nye:show-ready')ready=true;else if(e.data?.nye==='celebrated')endShow()});","""if(e.data==='nye:show-ready'){ready=true;if(frame.ending)ahead=MIDNIGHT+136000-Date.now()}
 else if(e.data?.nye==='opening'&&showing){document.body.classList.remove('covered');frame.classList.add('open');$('#stop').hidden=true;open({after:e.data.after||0,auto:!!timer})}
 else if(e.data?.nye==='celebrated')endShow()});
/* index.html#ending plays the last seconds of the show and its split onto this page, to look at it on any day */
if(location.hash==='#ending')setTimeout(()=>{const m=MIDNIGHT-Date.now();if(m<13*60000&&m>-6*60000)return;$('#stop').hidden=false;loadShow();frame.ending=true},500);""")
sub("&&gone<LATE_JOIN+10)","&&(gone<LATE_JOIN+10||frame.ending))")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('return.html','w').write(s);print(len(s))
