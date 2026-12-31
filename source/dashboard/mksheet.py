# last.html -> sheet.html: the test results sheet (Google Form responses). Runs last, after mklast.py
import re,hashlib
s=open('last.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
def line(start,new):
    global s
    assert s.count(start)==1,(s.count(start),start);i=s.index(start);j=s.index('\n',i);s=s[:i]+new+s[j:]
SHEET='https://docs.google.com/spreadsheets/d/1nOLdspv1gXh3Tn4KOauICSiBsgAyEQvpBkvr7W_XnpA/edit?gid=1948710325#gid=1948710325'
i=s.index('</style></head>');s=s[:i]+'''
/* ---- an operator or an app without a test yet ---- */
.st.none p{background:rgba(255,255,255,.16);color:#fff}.st li.na{opacity:.45}.mini .s2.none{background:rgba(255,255,255,.16);color:#fff}
.sd>span{white-space:pre-line;line-height:1.12}
/* four digits on a side phone */
.mini .n4 .n{zoom:.8}.mini .q6 .q{zoom:.8}
.ch .nil{margin:auto;color:var(--soft);font-size:calc(28*var(--u));font-weight:500;text-align:center}
'''+s[i:]
# ---- real results next to the sample ones ----
sub("const VT=t=>","""/* REAL: false while the numbers are samples, true from the first result in the sheet. TESTED: every result per place and operator, oldest first */
let REAL=false;const TESTED=LOCS.map(()=>OPS.map(()=>[])),lastOf=(l,o)=>TESTED[l][o].at(-1),tested=l=>!REAL||TESTED[l].some(a=>a.length);
const N=v=>v==null?'–':v<9.95?Math.round(v*10)/10:Math.round(v); /* small numbers keep one decimal */
const VT=t=>""")
sub('const HIST=8,past=(o,i,loc,m="down")=>Array.from','const HIST=8,past=(o,i,loc,m="down")=>REAL?TESTED[loc][OPS.indexOf(o.name)].map(r=>r.speed[i][m]).filter(v=>v!=null).slice(-HIST):Array.from')
sub("const spark=(v,t,m=\"down\")=>{const lo=","const spark=(v,t,m=\"down\")=>{if(!v.length)return`<div class=\"sp${m===\"up\"?\" u\":\"\"}\"></div>`;if(v.length===1)v=[v[0],v[0]];const lo=")
line("const state=(n,a)=>","""const state=(n,a)=>{const bad=a.filter(x=>x[1]===false),q=a.filter(x=>x[1]!=null).length,k=bad.length;return`<div class="st${k?' bad':q?'':' none'}" role="group" aria-label="${n}: ${k?`${k} of ${q} failed, ${bad.map(x=>x[0]).join(', ')}`:q?'all OK':'not tested yet'}"><p>${k?k+'/'+q+SAD:q?YES+'ALL OK':'–'}</p><ul>${a.map(([t,y])=>`<li class="${y===false?'no':y==null?'na':''}${/TikTok|YouTube|VoLTE/.test(t)?' pad':/Facebook|Viber/.test(t)?' trim':''}"><span>${t==='SMS'?SMS:`<img src="${LOGO[t]}" alt="${t}">`}</span></li>`).join('')}</ul></div>`};""")
line("const half=(name,a)=>","""const half=(name,a)=>{const bad=a.filter(x=>x[1]===false),q=a.filter(x=>x[1]!=null).length,k=bad.length;return`<div class="s2${k?' bad':q?'':' none'}${k>3?' many':''}" role="group" aria-label="${name}: ${k?`${k} of ${q} failed, ${bad.map(x=>x[0]).join(', ')}`:q?'all OK':'not tested yet'}">${k?`<p>${k}/${q}${SAD}</p><div>${bad.map(([t])=>`<span${/TikTok|YouTube|VoLTE/.test(t)?' class="pad"':''}>${t==='SMS'?SMS:`<img src="${LOGO[t]}" alt="${t}">`}</span>`).join('')}</div>`:q?`${TICK}<p>ALL OK</p>`:'<p>–</p>'}</div>`};""")
for k in('down','up','ping'):
    sub("${VT('%s')}${r.%s}"%({'down':'DL','up':'UL','ping':'RTT'}[k],k),"${VT('%s')}${N(r.%s)}"%({'down':'DL','up':'UL','ping':'RTT'}[k],k))
    sub("${VT('%s')}${x.%s}"%({'down':'DL','up':'UL','ping':'RTT'}[k],k),"${VT('%s')}${N(x.%s)}"%({'down':'DL','up':'UL','ping':'RTT'}[k],k))
sub("/* one operator, one phone */","/* when the shown test was sent in; empty when that operator has no test here yet */\nconst seenAt=(l,o)=>REAL?lastOf(l,OPS.indexOf(o.name))?.when:WHEN[l],stampOf=(f,l,o)=>{const w=seenAt(l,o);return w?f.format(w):''};\n/* one operator, one phone */")
sub("<span>${dayOf.format(WHEN[loc])}</span><span>${timeOf.format(WHEN[loc])}</span>","<span>${stampOf(dayOf,loc,o)}</span><span>${stampOf(timeOf,loc,o)}</span>")
sub("avg=(o,k)=>Math.round(o.speed.reduce((t,r)=>t+r[k],0)/3)","avg=(o,k)=>{const v=o.speed.map(r=>r[k]).filter(x=>x!=null);return v.length?v.reduce((t,x)=>t+x,0)/v.length:null}")
sub("m=Math.max(...v);return`<section","m=Math.max(1e-9,...v.filter(x=>x!=null));return`<section")
sub("<b>${v[i]}</b></p><i style=\"width:${v[i]/m*100}%","<b>${N(v[i])}</b></p><i style=\"width:${(v[i]||0)/m*100}%")
sub("function line(){const N=6,s=","function line(){if(REAL)return today();const N=6,s=")
i=s.index("function line(){");s=s[:i]+"""/* "Download today" from the sheet: the average download of every test here since 6 AM, one line per operator */
function today(){const now0=now(),mnl=now0+288e5,t0=Math.floor((mnl-216e5)/864e5)*864e5+216e5-288e5,span=Math.max(1,now0-t0),S=OPS.map((n,i)=>TESTED[loc][i].filter(r=>r.when>=t0&&r.when<=now0+6e5).map(r=>[Math.min(1,(r.when-t0)/span),avg(r,'down')]).filter(p=>p[1]!=null)),m=Math.max(1e-9,...S.flat().map(p=>p[1])),P=S.map(a=>a.map(([x,v])=>[x*190,150-v/m*140]));
 const e=P.map((p,i)=>p.length?[i,p.at(-1)[1]]:null).filter(Boolean).sort((a,b)=>a[1]-b[1]);for(let j=1;j<e.length;j++)if(e[j][1]-e[j-1][1]<30)e[j][1]=e[j-1][1]+30;const over=e.length?e.at(-1)[1]-150:0;if(over>0)for(const q of e)q[1]-=over;
 return`<section class="tile ch"><h3 class="dl" style="letter-spacing:-.045em">Download today</h3>${e.length?`<svg class="ln" viewBox="0 0 225 200" preserveAspectRatio="xMinYMin meet"><path d="M0 154h192" stroke="#35529f" stroke-width="2"/>${P.map((p,i)=>p.length?`<polyline points="${p.map(q=>q.map(z=>z.toFixed(1)).join()).join(' ')}" fill="none" stroke="${COL[OPS[i]]}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="${p.at(-1)[0].toFixed(1)}" cy="${p.at(-1)[1].toFixed(1)}" r="6" fill="${COL[OPS[i]]}"/>`:'').join('')}${e.map(([i,y])=>`<text x="202" y="${y+10}">${OPS[i][0]}</text>`).join('')}<text class="ax" x="0" y="188">6 AM</text><text class="ax" x="190" y="188" text-anchor="end">Now</text></svg>`:'<p class="nil">No tests here yet today</p>'}<div class="name">Chart<small>download today</small></div></section>`}
"""+s[i:]
sub('<div class="r">${logo(x.test)}<div><div class="n">','<div class="r">${logo(x.test)}<div class="${N(x.down)>999?"n4 ":""}${`${N(x.up)}${N(x.ping)}`.length>5?"q6":""}"><div class="n">')
# ---- cycle and ticker leave out places without a test ----
sub("const route=()=>scope<0?ORDER:AREAS[scope][1];","const spots=()=>scope<0?ORDER:AREAS[scope][1],route=()=>{const r=spots().filter(tested);return r.length?r:spots()}; /* places without any test yet are left out of the cycle */")
sub("if(!route().includes(l)){scope=areaOf(l);areas()}","if(!spots().includes(l)){scope=areaOf(l);areas()}")
sub("title:(areaOf(l)===0?'BGC ':'')+n,body:()=>BARORDER.map(n=>DATA[l].ops.find(o=>o.name===n)).map(o=>","title:(areaOf(l)===0?'BGC ':'')+n,on:()=>tested(l),body:()=>BARORDER.map(n=>DATA[l].ops.find(o=>o.name===n)).filter(o=>!REAL||lastOf(l,OPS.indexOf(o.name))).map(o=>")
sub("val:o=>`<span class=\"${c}\">${o.speed[i][k]}</span>`","val:o=>`<span class=\"${c}\">${N(o.speed[i][k])}</span>`")
sub("const q=o.apps.slice(a,b),bad=q.filter(x=>!x[1]);return bad.length?","const q=o.apps.slice(a,b).filter(x=>x[1]!=null),bad=q.filter(x=>!x[1]);return!q.length?'<span class=\"pg\">–</span>':bad.length?")
line("const add=()=>{const f=FEED","const add=()=>{for(let k=0;k<FEED.length&&FEED[made%FEED.length].on?.()===false;k++)made++;const i=made++%FEED.length,d=document.createElement('div');d.className='it';d.n=i;d.innerHTML=`<i class=\"mk\">${PIN}</i>${FEED[i].body()}`;rail.append(d)};")
sub(" box(FEED[at]);move=rail"," at=rail.firstChild.n;box(FEED[at]);move=rail")
sub("const done=move;at=(at+1)%FEED.length;rail.firstChild.remove()","const done=move;rail.firstChild.remove()")
sub("rz=setTimeout(()=>{move.onfinish=null;move.cancel();rail.replaceChildren();made=at;crawl()},250)});","rz=setTimeout(refeed,250)});\nfunction refeed(){if(!move)return;move.onfinish=null;move.cancel();rail.replaceChildren();made=at;crawl()}")
sub("const advance=()=>{front=(front+1)%3;if(front)return place();const r=route();goTo(r[(r.indexOf(loc)+1)%r.length])};","""/* all three operators always take their turn, also those without a test here: otherwise the phones stand still while the sheet has only a few answers */
const advance=()=>{front=(front+1)%3;if(front)return place();const r=route(),l=r[(r.indexOf(loc)+1)%r.length];l===loc?place():goTo(l)};""")
# ---- export and highlight preview ----
sub("sample=!LINK.good;","sample=!REAL;")
sub("DATA.forEach((d,l)=>d.ops.forEach((o,i)=>o.speed.forEach(","DATA.forEach((d,l)=>d.ops.forEach((o,i)=>seenAt(l,o)&&o.speed.forEach(")
sub("day.format(WHEN[l])","day.format(seenAt(l,o))")
sub("o.apps.map(a=>a[1]?'OK':'Failed')","o.apps.map(a=>a[1]==null?'':a[1]?'OK':'Failed')")
sub("const preview=()=>{const op=(front+tries++)%3,","const preview=()=>{const op=(front+tries++)%3;if(REAL){Object.assign(NEWS[loc][op],{came:Date.now(),till:0});return shine()} /* real numbers are never replaced */\n const ")
# ---- status ----
i=s.index("/* ============ RESULTS SHEET ============");j=s.index("const LINK={",i)
v=re.search(r"VERSION='([^']+)'",s)[1]
s=s[:i]+"""/* ============ RESULTS SHEET ============
   RESULTS_SHEET: the response sheet of the test form. "Go to GSheet" opens it. It must be shared as "Anyone with the link: Viewer".
   It is read every READ milliseconds. The columns are found by their names in the first row, so their order may change.
   Until the first result is in the sheet, the page shows samples and says so. After LATE without a good read the time turns red. */
const RESULTS_SHEET='"""+SHEET+"""',READ=15000,LATE=300000,VERSION='"""+v+"""';
"""+s[j:]
sub("const LINK={good:0,failed:false,video:''};","const LINK={good:0,failed:false,skipped:0,video:''};")
sub("const LIVE={results:true,video:true,chat:true};","const LIVE={results:false,video:true,chat:true};")
sub("SAMPLE STAGE: results and video are set to true by hand. When the real feeds are connected, start them as false and call\n   live('results',true) after a good read and live('video',true) while the stream plays, and false when either stops.","Results turn true with a good read of the sheet once it holds results. VIDEO IS STILL TRUE BY HAND: when the real stream is\n   connected, start it as false and call live('video',true) while it plays, and false when it stops.")
sub(":['ok','Synced '+clockOf.format(LINK.good)];",":['ok',REAL?'Synced '+clockOf.format(LINK.good):'Connected, no results yet'];")
sub("e.className='sd '+r[0];put(e.lastChild,LINK.good||LINK.failed?r[1]:'Sample data');","const s=!REAL;e.className='sd '+(s?'':r[0]);put(e.lastChild,s?'Sample data':r[1].replace(/^(Synced|Last sync) /,'$1\\n'));")
sub("['Results sheet',...r]","['Results sheet',r[0],r[1]+(LINK.skipped?`, ${LINK.skipped} skipped`:'')]")
i=s.index("const sync=rows=>{");j=s.index("\n",i)
s=s[:i]+r"""/* rows: every result in the sheet, as {loc, op, when, speed, apps, radio}. The newest one per place and operator goes on the phones, the older ones into the sparklines */
const EMPTY=()=>({speed:TESTS.map(()=>({down:null,up:null,ping:null})),apps:APPS.map(n=>[n,null]),radio:['','','','']});
const sync=rows=>{LINK.good=Date.now();LINK.failed=false;const first=!REAL&&rows.length>0;REAL||=rows.length>0;live('results',REAL);if(!REAL)return synced=true;
 const T=LOCS.map(()=>OPS.map(()=>[]));for(const r of rows)T[r.loc]?.[r.op]?.push({...EMPTY(),...r});let seen=first;
 T.forEach((a,l)=>a.forEach((h,o)=>{h.sort((x,y)=>x.when-y.when);const key=JSON.stringify(h),n=NEWS[l][o];TESTED[l][o]=h;if(n.key===key&&!first)return;n.key=key;
  const r=h.at(-1)||EMPTY(),d=DATA[l].ops[o];d.speed=TESTS.map((t,i)=>({test:t,down:null,up:null,ping:null,...r.speed[i]}));d.apps=r.apps;RADIO[l][o]=r.radio;seen||=l===loc;
  if(synced&&r.when>n.last){n.came=Date.now();n.till=0;if(l===loc)$('#phones').children[o]?.classList.remove('fresh')}n.last=r.when||0}));
 synced=true;if(first){refeed();if(!TESTED[loc][front].length)front=Math.max(0,TESTED[loc].findIndex(a=>a.length));place();if(!route().includes(loc)){front=Math.max(0,TESTED[route()[0]].findIndex(a=>a.length));goTo(route()[0]);seen=false}}if(seen)results();shine()};
/* one row per answer of the form. Text from the sheet never reaches the page: only numbers and known words are kept */
const readRows=t=>{const H=t[0].map(h=>String(h).trim().toUpperCase()),col=re=>H.findIndex(h=>re.test(h)),C={at:col(/^TIMESTAMP/),day:col(/^DATE/),main:col(/^MAIN LOC/),BGC:col(/^(BGC|BCG)/),MOA:col(/^MOA/),MAKATI:col(/^MAKATI/),net:col(/^NETWORK/),tech:col(/^TECH/),pci:col(/^PCI/),rsrp:col(/^RSRP/),sinr:col(/^SINR/)};
 if(C.at<0||C.net<0||C.main<0)throw new Error('other columns');
 const S=[/^OOKLA/,/^OPEN ?SIGNAL/,/^FAST/].map(re=>['DL','UL','PING'].map(k=>H.findIndex(h=>re.test(h)&&h.endsWith(k)))),A=[/^FACEBOOK/,/^TIK ?TOK/,/^YOUTUBE/,/^GCASH/,/^VOLTE/,/^SMS/,/^WHATSAPP/,/^VIBER/].map(re=>H.flatMap((h,i)=>re.test(h)?[i]:[]));
 const num=v=>{const m=/-?\d+(\.\d+)?/.exec(String(v??'').replace(/,/g,''));return m?+m[0]:null},pos=v=>{const n=num(v);return n==null?null:Math.abs(n)};
 /* OK, NOT OK, NO SIGNAL or NULL; VoLTE, SMS, WhatsApp and Viber hold how many of 5 tries worked, as in the ASEAN dashboard */
 const good=v=>{v=String(v??'').trim();if(!v||/^(null|n\/?a|-)$/i.test(v))return null;if(/^(no|fail|x$|ng$)/i.test(v))return false;if(/^(ok|pass|yes|good|success)/i.test(v))return true;const f=/^(\d+(?:\.\d+)?)\s*(?:\/\s*(\d+))?/.exec(v);return f?+f[1]>=+(f[2]||5):null};
 const when=v=>{const m=/^(\d{1,2})\/(\d{1,2})\/(\d{4})(?:[ ,]+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*([AP]M)?)?/i.exec(String(v??'').trim());if(!m)return 0;let h=+(m[4]||0);if(m[7])h=h%12+(/p/i.test(m[7])?12:0);return Date.UTC(+m[3],m[1]-1,+m[2],h,+(m[5]||0),+(m[6]||0))-288e5};
 /* the Date the tester entered is the time of the test. A Date without a time gets the time of the answer. No Date, or one later than the answer itself: the Timestamp */
 const tested=r=>{const t=when(r[C.at]);let d=when(r[C.day]);if(!d)return t;if(t&&!/:/.test(r[C.day]))d+=(t+288e5)%864e5;return t&&d>t+600000?t:d};
 const place=r=>{const m=String(r[C.main]??'').toUpperCase(),v=k=>C[k]<0?'':String(r[C[k]]??'');return/BGC|BCG/.test(m)?AREAS[0][1][[/stage/i,/amph/i,/abenson/i,/terra/i].findIndex(x=>x.test(v('BGC')))]:/MOA/.test(m)?AREAS[1][1][[/north/i,/south/i,/stage/i].findIndex(x=>x.test(v('MOA')))]:/MAKATI/.test(m)?AREAS[2][1][[/^(?!.*paseo).*makati/i,/paseo/i].findIndex(x=>x.test(v('MAKATI')))]:-1};
 let skipped=0;const out=[];for(const r of t.slice(1)){if(!r.some(v=>String(v??'').trim()))continue;const loc=place(r),op=[/smart/i,/globe/i,/dito/i].findIndex(x=>x.test(r[C.net]??'')),at=tested(r);
  if(!(loc>=0)||op<0||!at){skipped++;continue}
  const rs=num(r[C.rsrp]);out.push({loc,op,when:at,speed:S.map(([d,u,p])=>({down:pos(r[d]),up:pos(r[u]),ping:pos(r[p])})),
   apps:APPS.map((n,i)=>{const g=A[i].map(c=>good(r[c]));return[n,g.includes(false)?false:g.includes(true)?true:null]}),
   radio:[/5G|NR/i.test(r[C.tech]??'')?'5G':/4G|LTE/i.test(r[C.tech]??'')?'4G':'',rs==null?'':-Math.round(Math.abs(rs)),num(r[C.sinr])==null?'':Math.round(num(r[C.sinr])),num(r[C.pci])==null?'':Math.abs(Math.round(num(r[C.pci])))]})}
 LINK.skipped=skipped;return out};
/* ways to the sheet: on claude.ai through the viewer's own Google Sheets connector; elsewhere straight from Google, which needs the link sharing */
const SID=/\/d\/([\w-]+)/.exec(RESULTS_SHEET)?.[1],GID=/gid=(\d+)/.exec(RESULTS_SHEET)?.[1]||'0';
const viaClaude=async()=>{const m=await window.claude.use('mcp');if(!m)throw new Error('no connector');const r=await m.callTool('Google Sheets','get_values',{spreadsheetId:SID,range:"'Form Responses 1'!A1:AM5000"});let p=r.payload??r;if(typeof p==='string')p=JSON.parse(p);if(!Array.isArray(p?.values)){const c=r.content?.find(c=>c.type==='text');p=c?JSON.parse(c.text):p}if(!Array.isArray(p?.values))throw new Error('no values');return p.values};
const toRows=t=>{const o=[];let r=[],f='',q=false;for(let i=0;i<t.length;i++){const c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}else if(c==='"')q=true;else if(c===','){r.push(f);f=''}else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;r.push(f);o.push(r);r=[];f=''}else f+=c}if(f||r.length){r.push(f);o.push(r)}return o};
const viaGoogle=async()=>{const base=`https://docs.google.com/spreadsheets/d/${SID}/`,end=`&gid=${GID}&_=${Date.now()}`;
 for(const u of['export?format=csv','gviz/tq?tqx=out:csv&headers=1'])try{const r=await fetch(base+u+end,{cache:'no-store',credentials:'omit',signal:AbortSignal.timeout(12000)}),t=await r.text();if(r.ok&&!/^\s*</.test(t))return toRows(t)}catch{}
 return new Promise((ok,no)=>{const cb='rs'+Date.now(),el=document.createElement('script'),stop=(f,v)=>{clearTimeout(t);el.remove();window[cb]=()=>{};f(v)},t=setTimeout(()=>stop(no,new Error('timed out')),12000);window[cb]=d=>d?.status==='ok'?stop(ok,[d.table.cols.map(c=>c.label),...d.table.rows.map(r=>r.c.map(c=>c?String(c.f??c.v??''):''))]):stop(no,new Error('not shared'));el.onerror=()=>stop(no,new Error('blocked'));el.src=base+'gviz/tq?headers=1&tqx=out:json;responseHandler:'+cb+end;document.head.append(el)})};
let misses=0;const readSheet=async()=>{try{sync(readRows(await(window.claude?.use?viaClaude():viaGoogle())));misses=0}catch(e){if(++misses>1||!LINK.good)syncFailed()}setTimeout(readSheet,(document.hidden?4:1)*(misses>2?2:1)*(window.claude?.use?2:1)*READ)};"""+s[j:]
sub("areas();draw();setInterval(tick,200);open();","areas();draw();setInterval(tick,200);open();if(SID)setTimeout(readSheet,500);")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('sheet.html','w').write(s);print(len(s))
