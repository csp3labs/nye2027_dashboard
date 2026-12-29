# parts.html -> pick.html: several areas and several test points can be chosen. Areas alone are cycled point by point; two or more points become one average per area. Runs after mkparts.py, before mkmobile.py
import re,hashlib
s=open('parts.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
.drawer h4 small{font-size:calc(25*var(--u));font-weight:600;color:#ffd35c;margin-left:calc(12*var(--u))}
'''+s[i:]
sub('<h4>Cycle through</h4>','<h4>Areas</h4>');sub('<h4>Test location</h4>','<h4>Test points<small id="how" role="status"></small></h4>')
# ---- what is chosen ----
sub(",scope=pick(BACK.scope,-1,AREAS.length-1,-1); /* scope: -1 cycles every main location, 0 to 2 stays within BGC, MOA or Makati */",""";
/* ============ AREAS AND TEST POINTS ============
   AR: the chosen areas, none means all. PICK: the chosen test points. No point chosen: every point of the chosen areas takes its turn, one by one.
   One point: only that one. Two or more: one average per area, of its chosen points only; areas are never mixed. */
const AR=new Set((Array.isArray(BACK.ar)?BACK.ar:BACK.scope>=0?[BACK.scope]:[]).filter(a=>AREAS[a])),spots=()=>ORDER.filter(l=>!AR.size||AR.has(areaOf(l)));
const PICK=new Set((Array.isArray(BACK.pk)?BACK.pk:isAvg(loc)?spots():[]).filter(l=>spots().includes(l))),usedIn=a=>AREAS[a][1].filter(l=>PICK.has(l));
const route=()=>{if(PICK.size===1)return[...PICK];const all=PICK.size?AREAS.map((_,a)=>LOCS.length+a).filter(l=>usedIn(areaOf(l)).length):spots(),r=all.filter(tested);return r.length?r:all}; /* places without any test yet are left out of the cycle */
const partName=a=>{const u=usedIn(a),n=AREAS[a][1].length;return u.length===1?LOCS[u[0]]:u.length<n?`${u.length} of ${n} points`:n>2?`All ${n} points`:'Both points'};""")
j=s.index("const spots=()=>scope<0?");k=s.index("const goTo=l=>",j)
s=s[:j]+"""const areas=()=>{$('#fAr').innerHTML=[['All',-1],...AREAS.map(([n],i)=>[n,i])].map(([n,i])=>`<button data-a="${i}" aria-pressed="${i<0?!AR.size:AR.has(i)}">${n}</button>`).join('');
 $('#fLoc').innerHTML=`<button data-k="-1" aria-pressed="${PICK.size>1&&PICK.size===spots().length}">All (average)</button>`+spots().map(l=>`<button data-k="${l}" aria-pressed="${PICK.has(l)}">${LOCS[l]}</button>`).join('');
 $('#how').textContent=PICK.size>1?'average per area':PICK.size?'only this one':'one by one'};
/* after a change of choice: new averages, and a place that belongs to the choice */
const chosen=()=>{areas();avgNow();const r=route();if(!r.includes(loc)){front=0;goTo(r[0])}else draw();restart()};
const pickArea=a=>{const all=PICK.size>1&&PICK.size===spots().length;if(a<0)AR.clear();else if(!AR.delete(a))AR.add(a);if(AR.size===AREAS.length)AR.clear();
 if(all){PICK.clear();spots().forEach(l=>PICK.add(l))}else for(const l of[...PICK])if(!spots().includes(l))PICK.delete(l);chosen()};
const pickPoint=l=>{if(l>=0){if(!PICK.delete(l))PICK.add(l)}else{const all=PICK.size===spots().length;PICK.clear();if(!all)spots().forEach(x=>PICK.add(x))}chosen()};
/* a tap on the map or on the names above the phones goes there; it never adds to an average */
const jump=l=>{const a=areaOf(l);if(PICK.size>1){const v=LOCS.length+a;if(!usedIn(a).length||v===loc)return;goTo(v);return restart()}
 if(AR.size&&!AR.has(a)){AR.clear();AR.add(a)}if(PICK.size){PICK.clear();PICK.add(l)}areas();goTo(l);restart()};
"""+s[k:]
sub("else if(b.dataset.a){scope=+b.dataset.a;areas();const r=route();if(!r.includes(loc)){front=0;goTo(r[0])}restart()}else if(b.dataset.l){const l=+b.dataset.l;if(!isAvg(l)&&!spots().includes(l)){scope=areaOf(l);areas()}goTo(l);restart()}","else if(b.dataset.a)pickArea(+b.dataset.a);else if(b.dataset.k)pickPoint(+b.dataset.k);else if(b.dataset.l)jump(+b.dataset.l);")
sub("""$('#mLoc').innerHTML=$('#fLoc').innerHTML=`<button data-l="${LOCS.length+areaOf(loc)}" aria-pressed="${isAvg(loc)}">All (average)</button>`+ORDER.map(i=>`<button data-l="${i}" aria-pressed="${i===loc}">${LOCS[i]}</button>`).join('')""","""$('#mLoc').innerHTML=(PICK.size>1?route():spots()).map(l=>`<button data-l="${l}" aria-pressed="${l===loc}">${nameOf(l)}${isAvg(l)?' average':''}</button>`).join('')""")
sub("loc,front,scope,auto:","loc,front,ar:[...AR],pk:[...PICK],auto:")
sub("avgNow();areas();draw();setInterval(","avgNow();if(PICK.size?!route().includes(loc):isAvg(loc))loc=route()[0];areas();draw();setInterval(")
# ---- the averages use the chosen points only ----
sub("averages=()=>AREAS.map(([,ls],a)=>{let R=","averages=()=>AREAS.map(([,every],a)=>{const ls=usedIn(a).length?usedIn(a):every;let R=")
sub('"All (average)" under Test location shows, per operator, the average of every test of the area\'s locations on one day: the newest day with a test in that\n   area,','Two or more test points chosen in the menu: per area and operator, the average of every test at its chosen points on one day: the newest day with a test\n   there,')
sub("isAvg(loc)?[l,LOCS.length+areaOf(l)]:[l]","isAvg(loc)&&PICK.has(l)?[l,LOCS.length+areaOf(l)]:[l]")
# ---- map ----
# MOA stands a little to the right, so that the name on the left of MOA Stage fits
sub("return{k,x:clamp(-P[i][0]*k,-138-lo[0]*k,138-hi[0]*k)","return{k,x:clamp(-P[i][0]*k,-138-lo[0]*k,138-hi[0]*k)+(a===1?28:0)");sub("return{k,x:-(lo[0]+hi[0])/2*k,","return{k,x:a===1?28-P[2][0]*k:-(lo[0]+hi[0])/2*k,")
sub("""if(from===l)return;shown=l;flight.forEach(f=>f.cancel());flight=[];
 mapEl""","""if(from===l)return isAvg(l)&&mapWords(l);shown=l;flight.forEach(f=>f.cancel());flight=[];
 mapWords(l);still(l);names(l);
@@mapEl""")
i=s.index("@@mapEl");j=s.index("still(l);names(l);",i);w=s[i+2:j];s=s[:i].rstrip('\n')+s[j+len("still(l);names(l);"):]
w=w.replace("""isAvg(l)?AREAS[a][1].length>2?`All ${AREAS[a][1].length} locations`:"Both locations":LOCS[l]""","isAvg(l)?partName(a):LOCS[l]").replace("isAvg(l)?areaOf(+p.dataset.l)===a:","isAvg(l)?PICK.has(+p.dataset.l):")
assert 'partName(a)' in w and 'PICK.has' in w
sub("function showMap(l){","function mapWords(l){const a=areaOf(l);\n "+w.strip()+"}\nfunction showMap(l){")
# ---- the exported sheet follows the choice ----
sub("AREAS.forEach(([n],a)=>OPS.forEach((name,i)=>{const l=","AREAS.forEach(([n,ls],a)=>usedIn(a).length&&OPS.forEach((name,i)=>{const l=")
sub("n,'Average of all locations',","n,(u=>u.length===1?LOCS[u[0]]:u.length===ls.length?'Average of all test points':'Average of '+u.map(l=>LOCS[l]).join(', '))(usedIn(a)),")
sub("else DATA.slice(0,LOCS.length).forEach((d,l)=>d.ops.forEach(","else (PICK.size?[...PICK]:spots()).map(l=>[DATA[l],l]).forEach(([d,l])=>d.ops.forEach(")
assert not re.search(r'\bscope\b(?!>=0|\])',re.sub(r'base64,[^)\'"]*','',s)),'scope left'
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('pick.html','w').write(s);print(len(s))
