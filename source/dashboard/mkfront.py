# return.html -> front.html: when the launch page opens onto the dashboard, Globe stands in the middle of the three phones. Runs last, after mkreturn.py
import re,hashlib
s=open('return.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
sub("setInterval(tick,200);open();","""setInterval(tick,200);
/* FIRST: the operator in the middle when the launch page opens onto this page, counted from that moment. If it has no result at the place on show, the first place that has one is shown */
if(self!==top&&window.name==='nye-launch'){const FIRST=OPS.indexOf('Globe'),middle=()=>{front=FIRST;const has=l=>!REAL||TESTED[l][FIRST].length>0,l=has(loc)?loc:route().find(has);if(l===undefined||l===loc)place();else goTo(l);if(timer)auto(true)};
 if(BACK.front===undefined)middle();let told=false;addEventListener('message',e=>{if(e.source===parent&&e.data?.nye==='open'&&!told){told=true;middle()}})}
open();""")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('front.html','w').write(s);print(len(s))
