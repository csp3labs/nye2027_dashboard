# ding.html (or trend.html, given as argument) -> avg.html: "All (average)" shows a main area's average of the day on the phones. Off by default. Runs after mkding.py (and mktrend.py), before mkmobile.py
import re,hashlib,sys
s=open(sys.argv[1] if len(sys.argv)>1 else 'ding.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# ---- an area's average has a place number of its own, after the test locations: 7 BGC, 8 MOA, 9 Makati ----
sub("areaOf=l=>AREAS.findIndex(a=>a[1].includes(l))","isAvg=l=>l>=LOCS.length,areaOf=l=>isAvg(l)?l-LOCS.length:AREAS.findIndex(a=>a[1].includes(l)),nameOf=l=>isAvg(l)?AREAS[areaOf(l)][0]:LOCS[l]")
sub("past=(o,i,loc,m=\"down\")=>REAL?","past=(o,i,loc,m=\"down\")=>isAvg(loc)?TREND[areaOf(loc)][OPS.indexOf(o.name)].map(r=>r.speed[i][m]).filter(v=>v!=null):REAL?")
sub("tested=l=>!REAL||TESTED","TREND=AREAS.map(()=>OPS.map(()=>[])),tested=l=>!REAL||TESTED")
sub("""tech=t=>/NR|5G/i""","""tech=t=>t==='4/5G'?t:/NR|5G/i""")
sub("const seenAt=(l,o)=>REAL?","const seenAt=(l,o)=>REAL||isAvg(l)?")
sub("<span>${stampOf(dayOf,loc,o)}</span><span>${stampOf(timeOf,loc,o)}</span>","${isAvg(loc)?avgStamp(loc,o):`<span>${stampOf(dayOf,loc,o)}</span><span>${stampOf(timeOf,loc,o)}</span>`}")
sub("${PIN}${LOCS[loc]}</span><em>PCI</em> ${has(RAD(o,loc)[3])}</div>","${PIN}${nameOf(loc)}</span>${isAvg(loc)?'<em>Average</em>':`<em>PCI</em> ${has(RAD(o,loc)[3])}`}</div>")
sub("<span${LOCS[loc].length>12?","<span${nameOf(loc).length>12?")
sub("b=r.children[loc];","b=r.querySelector('[aria-pressed=true]');")
sub("pick(BACK.loc,0,LOCS.length-1,0)","pick(BACK.loc,0,LOCS.length+AREAS.length-1,0)")
sub('<text x="7.6" y="7" text-anchor="middle">','<text x="7.6" y="7" text-anchor="middle"${t===\'4/5G\'?\' style="font-size:7.4px;letter-spacing:-.3px"\':\'\'}>')
# ---- map: the whole area, every spot lit ----
sub(" return{k,x:clamp(-P[i][0]*k,"," if(i<0)return{k,x:-(lo[0]+hi[0])/2*k,y:clamp(-(lo[1]+hi[1])/2*k-34,(a===1?-125:-150)-lo[1]*k,Math.min(112,low)-hi[1]*k)};\n return{k,x:clamp(-P[i][0]*k,")
sub('<b class="sp1">${LOCS[l]}</b>','<b class="sp1">${isAvg(l)?AREAS[a][1].length>2?`All ${AREAS[a][1].length} locations`:"Both locations":LOCS[l]}</b>')
sub("p.setAttribute('aria-pressed',+p.dataset.l===l)","p.setAttribute('aria-pressed',isAvg(l)?areaOf(+p.dataset.l)===a:+p.dataset.l===l)")
# ---- choosing it ----
sub("$('#now').textContent=LOCS[loc]","$('#now').textContent=nameOf(loc)+(isAvg(loc)?' average':'')")
sub("$('#mLoc').innerHTML=$('#fLoc').innerHTML=ORDER.map(","$('#mLoc').innerHTML=$('#fLoc').innerHTML=`<button data-l=\"${LOCS.length+areaOf(loc)}\" aria-pressed=\"${isAvg(loc)}\">All (average)</button>`+ORDER.map(")
sub("route=()=>{const r=spots()","route=()=>{if(isAvg(loc)){const v=scope<0?AREAS.map((_,i)=>LOCS.length+i):[LOCS.length+scope],r=v.filter(tested);return r.length?r:v}const r=spots()")
sub("if(!spots().includes(l)){scope","if(!isAvg(l)&&!spots().includes(l)){scope")
# ---- the averages ----
sub("/* FILTER: the chosen dates","""/* ============ AREA AVERAGES ============
   "All (average)" under Test location shows, per operator, the average of every test of the area's locations on one day: the newest day with a test in that
   area, or all the dates chosen in the filter. Each test counts once. An app or service is OK only when it was OK in every test. The small lines
   show the day from its first to its last test, in up to 8 steps. */
const mean=v=>{v=v.filter(x=>typeof x==='number'&&!isNaN(x));return v.length?v.reduce((t,x)=>t+x,0)/v.length:null},speeds=R=>TESTS.map((_,i)=>Object.fromEntries(['down','up','ping'].map(k=>[k,mean(R.map(r=>r.speed[i][k]))])));
const averages=()=>AREAS.map(([,ls],a)=>{let R=REAL?ls.flatMap(l=>TESTED[l].flatMap((h,op)=>h.map(r=>({...r,op})))):ls.flatMap(l=>DATA[l].ops.map((o,op)=>({op,when:WHEN[l],speed:o.speed,apps:o.apps,radio:RADIO[l][op]})));
 const last=Math.max(...R.map(r=>r.when));if(!FILTER.date.size)R=R.filter(r=>dayKey(r.when)===dayKey(last));
 return OPS.map((_,op)=>{const q=R.filter(r=>r.op===op).sort((x,y)=>x.when-y.when),n=q.length;if(!n){TREND[a][op]=[];return null}
  const steps=Math.min(HIST,n);TREND[a][op]=Array.from({length:steps},(_,i)=>({speed:speeds(q.slice(Math.floor(i*n/steps),Math.floor((i+1)*n/steps)))}));
  const T=new Set(q.map(r=>r.radio[0]).filter(Boolean).map(t=>/5G|NR/i.test(t)?'5G':'4G')),round=v=>v==null?'':Math.round(v);
  return{when:q.at(-1).when,n,days:new Set(q.map(r=>dayKey(r.when))).size,smp:q.some(r=>r.smp),speed:speeds(q),
   tries:APPS.map((_,i)=>{const t=q.map(r=>r.apps[i][1]).filter(x=>x!=null);return[t.filter(Boolean).length,t.length]}),
   apps:APPS.map((m,i)=>{const t=q.map(r=>r.apps[i][1]).filter(x=>x!=null);return[m,t.length?t.every(Boolean):null]}),
   radio:[T.size>1?'4/5G':[...T][0]||'',round(mean(q.map(r=>r.radio[1]))),round(mean(q.map(r=>r.radio[2]))),'']}})});
const avgStamp=(l,o)=>{const r=lastOf(l,OPS.indexOf(o.name));return r?`<span>${r.days>1?r.days+' dates':dayOf.format(r.when)}</span><span>${r.n} ${r.n===1?'test':'tests'}</span>`:'<span></span><span></span>'};
AREAS.forEach((_,a)=>{const l=LOCS.length+a;TESTED[l]=OPS.map(()=>[]);DATA[l]={loc:AREAS[a][0],ops:OPS.map(name=>({name,apps:[],speed:[]}))};RADIO[l]=OPS.map(()=>[]);NEWS[l]=OPS.map(()=>({last:0,came:0,till:0}))});
/* true when a number changed */
const avgNow=()=>{let moved=false;averages().forEach((A,a)=>A.forEach((r,op)=>{const l=LOCS.length+a,d=DATA[l].ops[op],e=r||EMPTY(),key=JSON.stringify([r,TREND[a][op]]);if(d.key===key)return;d.key=key;moved=true;TESTED[l][op]=r?[r]:[];d.speed=TESTS.map((t,i)=>({test:t,...e.speed[i]}));d.apps=e.apps;RADIO[l][op]=e.radio}));return moved};
/* FILTER: the chosen dates""")
sub("synced=true;if(first){refeed()","if(avgNow()&&isAvg(loc))seen=true;synced=true;if(first){refeed()")
# a new result also lights up its operator while the area's average is on show
sub("n.came=Date.now();n.till=0;if(l===loc)$('#phones').children[o]?.classList.remove('fresh')}n.last=","light(l,o)}n.last=")
sub("Object.assign(NEWS[l][o],{came:Date.now(),till:0});if(l===loc)$('#phones').children[o]?.classList.remove('fresh')}realLast","light(l,o)}realLast")
sub("const ding=()=>{","const light=(l,o)=>{for(const k of isAvg(loc)?[l,LOCS.length+areaOf(l)]:[l]){Object.assign(NEWS[k][o],{came:Date.now(),till:0});if(k===loc)$('#phones').children[o]?.classList.remove('fresh')}};\nconst ding=()=>{")
# ---- the exported sheet holds the averages of the three areas while an average is on show ----
sub(" DATA.forEach((d,l)=>d.ops.forEach((o,i)=>seenAt(l,o)&&"," if(isAvg(loc)){rows[0]=['Source','Area','Result','Date','Tests','Operator','Speed test','Download Mbps','Upload Mbps','PING ms','Network','RSRP dBm','SINR dB',...APPS];const one=v=>v==null?'':Math.round(v*10)/10;\n  AREAS.forEach(([n],a)=>OPS.forEach((name,i)=>{const l=LOCS.length+a,r=TESTED[l][i][0];if(r)r.speed.forEach((v,k)=>rows.push([!REAL||r.smp?'Sample data':'Results sheet',n,'Average of all locations',r.days>1?r.days+' dates':dayKey(r.when),r.n,name,TESTS[k],one(v.down),one(v.up),one(v.ping),r.radio[0]==='4/5G'?'4G and 5G':r.radio[0],r.radio[1],r.radio[2],...r.tries.map(([y,t])=>t?`${y} of ${t} OK`:'')]))}))}\n else DATA.slice(0,LOCS.length).forEach((d,l)=>d.ops.forEach((o,i)=>seenAt(l,o)&&")
sub("`NYE2027-results-${sample","`NYE2027-${isAvg(loc)?'area-averages':'results'}-${sample")
sub("areas();draw();setInterval(tick,200);","avgNow();areas();draw();setInterval(tick,200);")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('avg.html','w').write(s);print(len(s))
