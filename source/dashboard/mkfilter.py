# cs.html -> filt.html: date, hour and network filters in the menu, as in the ASEAN dashboard. Runs after mkchatsheet.py, before mkmobile.py
import re,hashlib
s=open('cs.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- which tests are shown: date and hour, several of each ---- */
.fms{display:grid;grid-template-columns:1fr 1fr;gap:calc(10*var(--u));position:relative}
.fms>button{height:calc(58*var(--u));padding:0 calc(20*var(--u));border-radius:calc(29*var(--u));border:calc(2*var(--u)) solid #35529f;display:flex;align-items:center;justify-content:space-between;gap:calc(8*var(--u));white-space:nowrap;letter-spacing:-.02em}
.fms>button.on{background:#6a2fe0;border-color:#c9a8ff}.fms>button svg{flex:none;width:calc(18*var(--u));height:calc(12*var(--u));fill:none;stroke:#fff;stroke-width:2.6}.fms>button[aria-expanded=true] svg{rotate:180deg}
.fml{position:absolute;z-index:3;left:0;right:0;top:calc(66*var(--u));max-height:calc(520*var(--u));overflow-y:auto;overscroll-behavior:contain;padding:calc(10*var(--u));border-radius:calc(22*var(--u));background:#0d1a4a;border:calc(2*var(--u)) solid #4a69c4;box-shadow:0 calc(14*var(--u)) calc(50*var(--u)) #02040c}.fml[hidden]{display:none}
.fml label{display:flex;align-items:center;gap:calc(16*var(--u));height:calc(56*var(--u));padding:0 calc(14*var(--u));border-radius:calc(14*var(--u));cursor:pointer;white-space:nowrap}.fml label:hover{background:#1b2f74}.fml label small{margin-left:auto;font-size:calc(24*var(--u));color:var(--soft)}
.fml input{flex:none;width:calc(28*var(--u));height:calc(28*var(--u));margin:0;accent-color:#8b4dff}.fml :focus-visible,.fms>button:focus-visible{outline:calc(3*var(--u)) solid #fff;outline-offset:calc(2*var(--u))}
.fmr{display:flex;align-items:center;justify-content:space-between;gap:calc(10*var(--u))}.fmr .none{color:#ffb3bd}
.flc{position:absolute;right:calc(112*var(--u));bottom:calc(32*var(--u));display:flex;align-items:center;gap:calc(12*var(--u));color:#ffd35c;text-align:right;white-space:pre-line;line-height:1.12;font-weight:600}.flc[hidden]{display:none}.flc svg{flex:none;width:calc(26*var(--u));height:calc(26*var(--u));fill:#ffd35c}
.mob .sd>span,.mob .flc{white-space:nowrap}.mob .flc{right:calc(20*var(--u));bottom:calc(100*var(--u));font-size:calc(24*var(--u));gap:calc(8*var(--u))}.mob .flc svg{width:calc(20*var(--u));height:calc(20*var(--u))}.mob .main:has(.flc:not([hidden])) .sd{left:calc(20*var(--u));right:auto}.mob .fml label{height:calc(64*var(--u))}.mob .fms>button{height:calc(64*var(--u));border-radius:calc(32*var(--u))}
'''+s[i:]
# ---- menu ----
CH='<svg viewBox="0 0 18 12" aria-hidden="true"><path d="M2 2l7 7 7-7"/></svg>'
sub('<div class="col"><h4>Cycle through</h4>',f'<div class="col"><h4>Show tests from</h4><div class="fms" id="fms"><button type="button" data-f="date" aria-expanded="false" aria-controls="fml"><span>All dates</span>{CH}</button><button type="button" data-f="hour" aria-expanded="false" aria-controls="fml"><span>All hours</span>{CH}</button><div class="fml" id="fml" role="group" hidden></div></div><div class="fmr"><p class="note" id="fmn" role="status"></p><div class="opt"><button type="button" id="fmc" hidden>Clear</button></div></div><h4>Cycle through</h4>')
sub('<div class="opt one"><button aria-pressed="true">All</button><button aria-pressed="false">LTE</button><button aria-pressed="false">5G</button></div>','<div class="opt one" id="fNet"><button data-n="" aria-pressed="true">All</button><button data-n="4G" aria-pressed="false">LTE</button><button data-n="5G" aria-pressed="false">5G</button></div>')
SD='<span class="sd" id="sd"><i></i><span></span></span>'
sub(SD,SD+'<button type="button" class="flc" id="flc" aria-label="Change the filter" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3h20l-8 9.500V21l-4-2.500v-6z"/></svg><span></span></button>')
# ---- the filter stands between the sheet and the page ----
sub("const sync=rows=>{LINK.good=Date.now();LINK.failed=false;const first=!REAL&&rows.length>0;REAL||=rows.length>0;live('results',REAL);if(!REAL)return synced=true;","""/* FILTER: the chosen dates, hours (0 to 23, Manila time) and network; empty means all. The page shows the newest matching test per place and operator */
const list=(v,ok)=>new Set(Array.isArray(v)?v.filter(ok):[]),FILTER={date:list(BACK.fd,x=>/^\\d{4}-\\d\\d-\\d\\d$/.test(x)),hour:list(BACK.fh,x=>/^\\d\\d?$/.test(x)),net:/^[45]G$/.test(BACK.fn)?BACK.fn:''};
let ALL=[];const dayKey=w=>new Date(w+288e5).toISOString().slice(0,10),hourKey=w=>String(new Date(w+288e5).getUTCHours());
const passes=(r,skip)=>(skip==='date'||!FILTER.date.size||FILTER.date.has(dayKey(r.when)))&&(skip==='hour'||!FILTER.hour.size||FILTER.hour.has(hourKey(r.when)))&&(!FILTER.net||r.radio?.[0]===FILTER.net);
const filtering=()=>FILTER.date.size>0||FILTER.hour.size>0||!!FILTER.net;
/* byHand: the filter changed, not the sheet, so nothing lights up as new */
const sync=(all,byHand=false)=>{if(!byHand){LINK.good=Date.now();LINK.failed=false}ALL=all;const first=!REAL&&all.length>0||byHand&&REAL;REAL||=all.length>0;if(!byHand)live('results',REAL);filterMenu();if(!REAL)return synced=true;const rows=all.filter(r=>passes(r));""")
sub("if(synced&&r.when>n.last)","if(synced&&!byHand&&r.when>n.last)")
sub("goTo(route()[0]);seen=false}}if(seen)results();shine()};","""goTo(route()[0]);seen=false}}if(seen)results();shine()};
const hourText=h=>`${h%12||12} ${h<12?'AM':'PM'}`,hourSpan=h=>`${h%12||12}:00–${h%12||12}:59 ${h<12?'AM':'PM'}`,dayText=k=>dayOf.format(Date.parse(k+'T12:00:00+08:00'));
let fOpen='';
function filterMenu(){const D=[...new Set(ALL.map(r=>dayKey(r.when)))].sort(),H=[...new Set(ALL.map(r=>hourKey(r.when)))].sort((a,b)=>a-b);
 if(ALL.length){for(const k of FILTER.date)if(!D.includes(k))FILTER.date.delete(k);for(const k of FILTER.hour)if(!H.includes(k))FILTER.hour.delete(k)}
 const on=filtering(),n=ALL.filter(r=>passes(r)).length,d=[...FILTER.date].sort(),h=[...FILTER.hour],[bd,bh]=$('#fms').children;
 put(bd.firstChild,d.length?d.length>1?d.length+' dates':dayText(d[0]):'All dates');put(bh.firstChild,h.length?h.length>1?h.length+' hours':hourText(+h[0]):'All hours');bd.classList.toggle('on',!!d.length);bh.classList.toggle('on',!!h.length);
 for(const b of[bd,bh])b.setAttribute('aria-expanded',b.dataset.f===fOpen);for(const b of $('#fNet').children)b.setAttribute('aria-pressed',b.dataset.n===FILTER.net);
 const note=$('#fmn');put(note,!ALL.length?'No results in the sheet yet':on?n?`${n} of ${ALL.length} ${ALL.length===1?'test':'tests'}`:'No tests match':`${ALL.length} ${ALL.length===1?'test':'tests'}`);note.classList.toggle('none',on&&!n&&ALL.length>0);$('#fmc').hidden=!on;
 const chip=$('#flc'),p=[d.length?d.length>1?d.length+' dates':dayText(d[0]):'',h.length?h.length>1?h.length+' hours':hourText(+h[0]):'',FILTER.net==='4G'?'LTE':FILTER.net].filter(Boolean);chip.hidden=!on||!ALL.length;put(chip.lastChild,n?p.length>2?p[0]+', '+p[2]+'\\n'+p[1]:p.join('\\n'):'No tests\\nmatch');
 const box=$('#fml');box.hidden=!fOpen;if(!fOpen){box.dataset.s='';return}
 const set=FILTER[fOpen],of=ALL.filter(r=>passes(r,fOpen)),key=fOpen==='date'?dayKey:hourKey,html=`<label><input type="checkbox" value=""${set.size?'':' checked'}>${fOpen==='date'?'All dates':'All hours'}</label>`+(fOpen==='date'?D:H).map(k=>`<label><input type="checkbox" value="${k}"${set.has(k)?' checked':''}>${fOpen==='date'?dayText(k):hourSpan(+k)}<small>${of.filter(r=>key(r.when)===k).length}</small></label>`).join('');
 if(box.dataset.s!==html){const was=box.contains(document.activeElement)?document.activeElement.value:null,top=box.scrollTop;box.dataset.s=html;box.innerHTML=html;box.setAttribute('aria-label',fOpen==='date'?'Dates':'Hours');box.scrollTop=top;if(was!==null)[...box.querySelectorAll('input')].find(i=>i.value===was)?.focus()}}
const refilter=()=>{sync(ALL,true);if(timer)auto(true)};""")
sub("const turn=d=>{front=","""$('#fml').addEventListener('change',e=>{const k=e.target.value,set=FILTER[fOpen];if(!k)set.clear();else e.target.checked?set.add(k):set.delete(k);refilter()});
$('#drawer').addEventListener('click',e=>{const b=e.target.closest('button');if(b?.dataset.f){fOpen=fOpen===b.dataset.f?'':b.dataset.f;return filterMenu()}
 if(b?.id==='fmc'){FILTER.date.clear();FILTER.hour.clear();FILTER.net='';fOpen='';return refilter()}if(b?.dataset.n!==undefined){FILTER.net=b.dataset.n;refilter()}if(fOpen&&!e.target.closest('#fml')){fOpen='';filterMenu()}});
$('#drawer').addEventListener('keydown',e=>{if(e.key==='Escape'&&fOpen){e.stopPropagation();const b=$(`#fms [data-f=${fOpen}]`);fOpen='';filterMenu();b.focus()}});
$('#flc').addEventListener('click',e=>{e.stopPropagation();menu(true)});
const turn=d=>{front=""")
# ---- the last chart follows the filter ----
a=s.index("function today(){");b=s.index("function line(){",a);t=s[a:b]
def ts(x,y,n=1):
    global t
    assert t.count(x)==n,(t.count(x),x[:80]);t=t.replace(x,y)
ts("const now0=now(),mnl=now0+288e5,t0=Math.floor((mnl-216e5)/864e5)*864e5+216e5-288e5,span=Math.max(1,now0-t0)","const day=!FILTER.date.size&&!FILTER.hour.size,W=day?[]:TESTED[loc].flat().map(r=>r.when),now0=day||!W.length?now():Math.max(...W),mnl=now0+288e5,t0=day||!W.length?Math.floor((mnl-216e5)/864e5)*864e5+216e5-288e5:Math.min(...W),span=Math.max(1,now0-t0),title=day?'Download today':'Download trend',far=!day&&W.length&&dayKey(t0)!==dayKey(now0),ends=day||!W.length?['6 AM','Now']:far?[dayOf.format(t0),dayOf.format(now0)]:[hourText(+hourKey(t0)),hourText(+hourKey(now0))]")
t=t.replace(">Download today</h3>",">${title}</h3>").replace('>6 AM</text>','>${ends[0]}</text>').replace('>Now</text>','>${ends[1]===ends[0]?\'\':ends[1]}</text>').replace("No tests here yet today","'+(day?'No tests here yet today':'No tests here')+'")
t=t.replace('class="ax" x="0" y="188">','class="ax" x="0" y="188"${far?\' style="font-size:24px"\':\'\'}>').replace('class="ax" x="190" y="188" text-anchor="end">','class="ax" x="190" y="188" text-anchor="end"${far?\' style="font-size:24px"\':\'\'}>')
assert t.count('24px')==2 and '${title}' in t and '${ends[0]}' in t and "(day?" in t
s=s[:a]+t+s[b:]
# ---- kept when a new version refreshes the page ----
sub("JSON.stringify({t:Date.now(),loc,","JSON.stringify({t:Date.now(),fd:[...FILTER.date],fh:[...FILTER.hour],fn:FILTER.net,loc,")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('filt.html','w').write(s);print(len(s))
