# demo.html -> ding.html: a phone with a new result blinks and a soft ding plays, together with its gold border. Runs after mkdemo.py, before mkmobile.py
import re,hashlib
s=open('demo.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- a new result: five slow blinks, less than one a second ---- */
.bk{position:absolute!important;inset:0;z-index:3;border-radius:inherit;pointer-events:none;opacity:0;background:#fff3cf}.ph.fresh .bk{animation:bk 1.25s ease-in-out 5}@keyframes bk{45%,55%{opacity:.36}}
@media(prefers-reduced-motion:reduce){.ph.fresh .bk{animation:none}}
'''+s[i:]
sub('<div class="scn">${','<div class="scn"><i class="bk"></i>${')
# the ding: one for all results that light up together, at most one in 3 seconds, silent in the last minute of the year and during the celebration
sub("const shine=()=>{","""const ding=()=>{const d=(MIDNIGHT-now())/1000;if(!SOUND.on||showing||d<=60&&d>-400||Date.now()-(ding.at||0)<3000)return;ding.at=Date.now();wakeSound();const c=SOUND.ctx;
 if(c?.state!=='running'){if(!ding.told)setTimeout(()=>{if(SOUND.ctx?.state!=='running'){ding.told=true;toast('Click anywhere to turn on the sound',9000)}},300);return}
 const t=c.currentTime+.02;[[1174.7,.15,1.5],[2349.3,.04,.8],[3520,.015,.4]].forEach(([f,v,l])=>{const o=c.createOscillator(),g=c.createGain();o.frequency.value=f;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.0001,t+l);o.connect(g).connect(c.destination);o.start(t);o.stop(t+l+.05)});ding.n=(ding.n||0)+1};
const shine=()=>{let lit=false;""")
sub("if(now-n.came<STALE)n.till=now+GLOW;n.came=0}p.classList.toggle('fresh',n.till>now)})};","if(now-n.came<STALE){n.till=now+GLOW;lit=true}n.came=0}p.classList.toggle('fresh',n.till>now)});if(lit)ding()};")
sub('>Clock sound</button>','>Sound</button>');sub("['Clock sound',","['Sound',");sub("'Clock sound is on'","'Sound is on'");sub("to turn on the clock sound'","to turn on the sound'")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('ding.html','w').write(s);print(len(s))
