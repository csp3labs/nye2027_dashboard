# location cycle: dash.html (dashboard with ticker) -> cyc.html
s=open('dash.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
sub('<h4>Location</h4>','<h4>Cycle through</h4><div class="opt" id="fAr"></div><h4>Test location</h4>')
sub('>Turn automatically</button>','>Auto cycle</button>')
# keep the phone elements when the location changes, so the turn still animates
sub("function phones(){$('#phones').innerHTML=DATA[loc].ops.map((o,i)=>`<article class=\"ph\" data-i=\"${i}\" aria-label=\"${o.name}\">${panel(o,loc)}</article>`).join('')}",
"function phones(){const a=$('#phones').children;if(a.length)DATA[loc].ops.forEach((o,i)=>a[i].innerHTML=panel(o,loc));else $('#phones').innerHTML=DATA[loc].ops.map((o,i)=>`<article class=\"ph\" data-i=\"${i}\" aria-label=\"${o.name}\">${panel(o,loc)}</article>`).join('')}")
sub("let loc=0,front=1,timer=0;","let loc=0,front=0,timer=0,scope=-1; /* scope: -1 cycles every main location, 0 to 2 stays within BGC, MOA or Makati */\nconst TURN=8000; /* how long each operator stays in front, in milliseconds */")
sub("const turn=d=>{front=(front+d+3)%3;place()},auto=on=>{clearInterval(timer);timer=on?setInterval(()=>turn(1),8000):0;",
'''/* the spots in the current cycle, in order; after Smart, Globe and DITO have each been in front, the next spot comes up */
const route=()=>scope<0?LOCS.map((_,i)=>i):AREAS[scope][1];
const areas=()=>{$('#fAr').innerHTML=[['All',-1],...AREAS.map(([n],i)=>[n,i])].map(([n,i])=>`<button data-a="${i}" aria-pressed="${i===scope}">${n}</button>`).join('')};
const goTo=l=>{const moved=areaOf(l)!==areaOf(loc);loc=l;draw();if(!matchMedia('(prefers-reduced-motion:reduce)').matches)for(const q of moved?['#map','#charts']:['#charts'])$(q).animate([{opacity:.15},{opacity:1}],{duration:700,easing:'ease-out'})};
const advance=()=>{front=(front+1)%3;if(front)return place();const r=route();goTo(r[(r.indexOf(loc)+1)%r.length])};
const restart=()=>{if(timer)auto(true)}; /* a manual change gets its full time on screen */
const turn=d=>{front=(front+d+3)%3;place();restart()},auto=on=>{clearInterval(timer);timer=on?setInterval(advance,TURN):0;''')
sub("else if(b.dataset.l){loc=+b.dataset.l;draw()}","else if(b.dataset.a){scope=+b.dataset.a;areas();const r=route();if(!r.includes(loc)){front=0;goTo(r[0])}restart()}else if(b.dataset.l){const l=+b.dataset.l;if(!route().includes(l)){scope=areaOf(l);areas()}goTo(l);restart()}")
sub("else if(b.dataset.o){front=+b.dataset.o;place()}","else if(b.dataset.o){front=+b.dataset.o;place();restart()}")
sub("if(p&&+p.dataset.i!==front){front=+p.dataset.i;place()}","if(p&&+p.dataset.i!==front){front=+p.dataset.i;place();restart()}")
sub("draw();setInterval(tick,1000);auto(!matchMedia('(prefers-reduced-motion:reduce)').matches);","areas();draw();setInterval(tick,1000);auto(true);")
open('cyc.html','w').write(s);print(len(s))
