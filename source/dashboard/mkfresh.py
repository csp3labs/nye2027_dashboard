# a new result lights up the border of that operator's phone: flip.html -> fresh.html
import hashlib,re
s=open('flip.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
R=re.findall(r'\.case\{[^}]*?border-radius:([^;}]+)',s)[-1];print('phone corner',R)
sub('.cards{display:none}','''/* ---- a new result has arrived: a gold light runs around that operator's phone ---- */
@property --ga{syntax:"<angle>";inherits:false;initial-value:0deg}
.ph::before,.ph::after{content:"";position:absolute;inset:-1.5cqw;border-radius:calc('''+R+''' + 1.5cqw);pointer-events:none;opacity:0;transition:opacity .9s}
.ph::before{box-shadow:0 0 calc(30*var(--u)) calc(9*var(--u)) rgba(255,205,60,.85),0 0 calc(80*var(--u)) calc(20*var(--u)) rgba(255,190,40,.5)}
.ph::after{z-index:4;padding:max(3px,calc(9*var(--u)));background:conic-gradient(from var(--ga),#ffc928 0 62%,#fff 84%,#fff 92%,#ffc928);-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.ph.fresh::before,.ph.fresh::after{opacity:1;transition-duration:.25s}.ph.fresh::after{animation:round 2.2s linear infinite}.ph.fresh::before{animation:glow 1.1s ease-in-out infinite alternate}
@keyframes round{to{--ga:360deg}}@keyframes glow{from{opacity:.55}}
@media(prefers-reduced-motion:reduce){.ph.fresh::before,.ph.fresh::after{animation:none!important}}
.cards{display:none}''')
sub('<button id="blocks"','<button id="demo">Try highlight</button><button id="blocks"')
sub("function draw(){phones();place();$('#charts').innerHTML=bars('Download','down','Mbps','dl')+bars('Upload','up','Mbps','ul')+bars('RTT','ping','ms','pg')+line();","""/* ============ NEW RESULTS ============
   When the results sheet is connected, call sync() after every read with one entry per place and operator:
   {loc, op, when, speed:[{down,up,ping} for Ookla, Opensignal, Fast.com], apps:[[name,ok]], radio:[tech,RSRP,SINR,PCI]}
   loc and op are positions in LOCS and OPS, when is the time of the test in milliseconds. Leave out a part that did not change.
   The first read only fills in the numbers. After that, a later time than before means a new result: the numbers change and the
   border of that operator's phone lights up for GLOW milliseconds. A result from a place that is not on show lights up when that
   place is next on show, unless it is older than STALE by then. */
const GLOW=10000,STALE=600000,NEWS=LOCS.map(()=>OPS.map(()=>({last:0,came:0,till:0})));
const take=(r,glow=true)=>{const o=DATA[r.loc].ops[r.op],n=NEWS[r.loc][r.op];
 r.speed?.forEach((v,i)=>v&&Object.assign(o.speed[i],v));if(r.apps)o.apps=r.apps;if(r.radio)RADIO[r.loc][r.op]=r.radio;if(r.when)WHEN[r.loc]=Math.max(WHEN[r.loc],r.when);
 if(glow){n.came=Date.now();n.till=0;if(r.loc===loc)$('#phones').children[r.op]?.classList.remove('fresh')}};
let synced=false;
const sync=rows=>{let seen=false;for(const r of rows){const n=NEWS[r.loc]?.[r.op];if(!n||!(r.when>n.last))continue;take(r,synced);n.last=r.when;seen||=r.loc===loc}synced=true;if(seen)results();shine()};
/* runs five times a second with the clock */
const shine=()=>{if(booting||document.hidden)return;const now=Date.now();[...$('#phones').children].forEach((p,i)=>{const n=NEWS[loc][i];if(n.came){if(now-n.came<STALE)n.till=now+GLOW;n.came=0}p.classList.toggle('fresh',n.till>now)})};
/* the menu's preview: made-up numbers for the operator in front, then the next one each time */
let tries=0;
const preview=()=>{const op=(front+tries++)%3,near=(v,k)=>Math.max(1,Math.round(v*(1+(Math.random()-.5)*k)));take({loc,op,when:Date.now(),speed:DATA[loc].ops[op].speed.map(v=>({down:near(v.down,.2),up:near(v.up,.2),ping:near(v.ping,.2)}))});results();shine()};
function results(){phones();place();$('#charts').innerHTML=bars('Download','down','Mbps','dl')+bars('Upload','up','Mbps','ul')+bars('RTT','ping','ms','pg')+line()}
function draw(){results();""")
sub("else if(b.id==='auto')auto(!timer);","else if(b.id==='auto')auto(!timer);else if(b.id==='demo'){menu(false);preview()}")
sub("if(x)(CLOCK==='C'","shine();if(x)(CLOCK==='C'")
b=re.search(r"const BUILD='([^']+)'",s)[1]
s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('fresh.html','w').write(s);print(len(s))
