# last sync, connections, version, export and picture: bar.html -> menu.html.  python3 mkmenu.py <version number>
import hashlib,re,sys,datetime
s=open('bar.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
sub('.cards{display:none}','''/* ---- last sync beside the phones; the menu in two columns: what is shown on the left, the system on the right ---- */
.sd{display:flex;align-items:center;gap:calc(10*var(--u));white-space:nowrap}.sd i,.cn i{flex:none;width:calc(16*var(--u));height:calc(16*var(--u));border-radius:50%;background:#7f8db8}
.sd.ok i,.cn .ok i{background:#2fdc8b;box-shadow:0 0 calc(10*var(--u)) #2fdc8b}.sd.bad i,.cn .bad i{background:#ff4257;box-shadow:0 0 calc(10*var(--u)) #ff4257}.sd.bad{color:#ffb3bd}
.drawer{width:calc(1262*var(--u))}.drawer .cols{flex:1;min-height:0;display:grid;grid-template-columns:calc(468*var(--u)) minmax(0,1fr);gap:calc(48*var(--u))}
.drawer .col{display:flex;flex-direction:column;gap:calc(14*var(--u));min-width:0}.drawer .col+.col{padding-left:calc(30*var(--u));border-left:calc(2*var(--u)) solid #24408f}
.cn{list-style:none;margin:0;padding:0;display:grid;gap:calc(9*var(--u))}.cn li{display:grid;grid-template-columns:auto auto minmax(0,1fr);white-space:nowrap;align-items:center;gap:calc(14*var(--u));font-size:calc(28*var(--u));line-height:1.2}.cn span{color:var(--soft);font-weight:500;text-align:right}.cn .ok span{color:#7df0b8}.cn .bad span{color:#ffb3bd}
.drawer .note{font-size:calc(26*var(--u));font-weight:500;color:var(--soft);line-height:1.25}.drawer .note:empty{display:none}.drawer .ver{margin-top:auto;padding-bottom:calc(8*var(--u))}
.toast{position:absolute;z-index:12;left:50%;bottom:calc(116*var(--u));translate:-50% 0;padding:calc(14*var(--u)) calc(28*var(--u));border-radius:calc(18*var(--u));background:#fff;color:#0a1550;font-size:calc(32*var(--u));font-weight:700;box-shadow:0 0 calc(40*var(--u)) #02040c;transition:opacity .3s,visibility .3s}.toast:empty{opacity:0;visibility:hidden}
.mob .drawer .cols{display:flex;flex-direction:column}.mob .drawer .col+.col{padding:0;border:0}
.cards{display:none}''')
sub('<span class="sd">Sample data</span>','<span class="sd" id="sd"><i></i><span></span></span>')
sub('<h4>Cycle through</h4>','<div class="cols"><div class="col"><h4>Cycle through</h4>')
sub('<h4>Controls</h4>','</div><div class="col"><h4>Controls</h4>')
sub('Tile names only</button></div></aside>','''Tile names only</button></div>
<h4>Connections</h4><ul class="cn" id="cn"></ul>
<h4>Results and picture</h4><div class="opt"><button id="xls">Export sheet</button><button id="gs">Go to GSheet</button><button id="png">Save as PNG</button></div><p class="note" id="gsn"></p>
<p class="note ver" id="ver"></p></div></div></aside><div class="toast" id="toast" role="status"></div>''')
sub("const sync=rows=>{","""/* ============ RESULTS SHEET ============
   RESULTS_SHEET: the link of the Google Sheet with the test results. "Go to GSheet" opens it. While it is empty the page says
   "Sample data" and "Not connected". Reading the sheet is not built yet: whatever reads it calls sync(rows) after every good read
   and syncFailed() when a read fails. After LATE milliseconds without a good read the time turns red. */
const RESULTS_SHEET='',LATE=300000,VERSION='@VERSION@';
const LINK={good:0,failed:false,video:''}; /* video: set to 'ok' while the stream plays, 'bad' when it stops */
const syncFailed=()=>{LINK.failed=true;live('results',false)};
const clockOf=new Intl.DateTimeFormat('en-US',{hour:'numeric',minute:'2-digit',timeZone:'Asia/Manila'});
const resultState=()=>!LINK.good?LINK.failed?['bad','Cannot read the sheet']:['','Not connected']:LINK.failed||Date.now()-LINK.good>LATE?['bad','Last sync '+clockOf.format(LINK.good)]:['ok','Synced '+clockOf.format(LINK.good)];
/* the line beside the phones, and the list in the menu while it is open */
const status=()=>{const r=resultState(),e=$('#sd');e.className='sd '+r[0];put(e.lastChild,LINK.good||LINK.failed?r[1]:'Sample data');
 if(!$('#drawer').classList.contains('open'))return;const c=$('#cts').textContent,L=[['Internet',...(navigator.onLine?['ok','Connected']:['bad','No connection'])],['Results sheet',...r],
  ['Video feed',LINK.video,{ok:'Playing',bad:'Stopped'}[LINK.video]||'Not connected'],['Live chat',...(c==='Live'?['ok','Connected']:/^(Reconnecting|No form link|Not sent)$/.test(c)?['bad',c]:['','This device only'])]];
 const h=L.map(([n,k,t])=>`<li class="${k}"><i></i>${n}<span>${t}</span></li>`).join('');if(status.h!==h)$('#cn').innerHTML=status.h=h};
const sync=rows=>{LINK.good=Date.now();LINK.failed=false;live('results',true);""")
sub("shine();if(x)(CLOCK===","shine();status();if(x)(CLOCK===")
sub("else if(b.id==='auto')auto(!timer);","else if(b.id==='auto')auto(!timer);else if(b.id==='xls')exportSheet();else if(b.id==='gs'){if(RESULTS_SHEET)window.open(RESULTS_SHEET,'_blank','noopener');else put($('#gsn'),'The results sheet is not linked yet.')}else if(b.id==='png')savePicture();")
sub("areas();draw();setInterval(tick,200);","""/* ============ EXPORT ============ */
$('#ver').textContent=VERSION;
let toastEnd=0;const toast=(t,ms=4000)=>{$('#toast').textContent=t;clearTimeout(toastEnd);if(ms)toastEnd=setTimeout(()=>$('#toast').textContent='',ms)};
const stamp=()=>new Date(Date.now()+288e5).toISOString().slice(0,16).replace('T','-').replace(':','');
const download=(blob,name)=>{const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),60000)};
/* the results now in the dashboard as a CSV file, which Excel and Google Sheets open: one line per place, operator and speed test */
const exportSheet=()=>{const day=new Intl.DateTimeFormat('sv-SE',{dateStyle:'short',timeStyle:'short',timeZone:'Asia/Manila'}),sample=!LINK.good;
 const cell=v=>{v=v??'';if(typeof v==='string'){if(/^[=+\\-@\\t]/.test(v))v="'"+v;if(/[",\\n]/.test(v))v='"'+v.replace(/"/g,'""')+'"'}return v};
 const rows=[['Source','Area','Location','Tested at','Operator','Speed test','Download Mbps','Upload Mbps','RTT ms','Network','RSRP dBm','SINR dB','PCI',...APPS]];
 DATA.forEach((d,l)=>d.ops.forEach((o,i)=>o.speed.forEach(r=>rows.push([sample?'Sample data':'Results sheet',AREAS[areaOf(l)][0],LOCS[l],day.format(WHEN[l]),o.name,r.test,r.down,r.up,r.ping,...RADIO[l][i],...o.apps.map(a=>a[1]?'OK':'Failed')]))));
 download(new Blob(['\\ufeff'+rows.map(r=>r.map(cell).join(',')).join('\\r\\n')],{type:'text/csv;charset=utf-8'}),`NYE2027-results-${sample?'sample-':''}${stamp()}.csv`);toast('Sheet exported')};
/* the dashboard as it looks at this moment, without the menu, as a 3840 x 2160 picture. It is drawn from a copy of the page */
const savePicture=async()=>{menu(false);toast('Saving the picture...',0);await new Promise(r=>setTimeout(r,60));
 try{const scr=$('#screen'),w=scr.offsetWidth,h=scr.offsetHeight,moving=new Map();
  for(const a of document.getAnimations()){const e=a.effect.target;if(a instanceof CSSAnimation||a.effect.pseudoElement||!scr.contains(e))continue;const c=getComputedStyle(e);moving.set(e,['transform','translate','rotate','opacity','clip-path','width','height','margin'].map(k=>[k,c.getPropertyValue(k)]))}
  const all=[...scr.querySelectorAll('*')],copy=scr.cloneNode(true),twin=[...copy.querySelectorAll('*')];
  all.forEach((e,i)=>{const m=moving.get(e);if(m)for(const[k,v]of m)twin[i].style.setProperty(k,v);if(e.scrollTop){for(const c of twin[i].children)c.style.transform=`translateY(${-e.scrollTop}px)`}if(e.tagName==='INPUT')twin[i].setAttribute('value',e.value)});
  copy.querySelectorAll('script,.drawer,.toast,.cards').forEach(e=>e.remove());copy.style.scale='';
  const body=document.createElement('body'),st=document.createElement('style');st.textContent=[...document.querySelectorAll('style')].map(e=>e.textContent).join('\\n')+'\\n*,*::before,*::after{animation:none!important;transition:none!important}';
  body.style.cssText=`--u:${w/1920}px;position:relative;width:${w}px;height:${h}px;margin:0`;copy.style.position='absolute';body.append(st,copy);
  const xml=new XMLSerializer().serializeToString(body).replace(/[\\u0000-\\u0008\\u000b\\u000c\\u000e-\\u001f]/g,''),im=new Image();
  im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="3840" height="2160" viewBox="0 0 ${w} ${h}"><foreignObject width="${w}" height="${h}">${xml}</foreignObject></svg>`);
  await im.decode();const cv=document.createElement('canvas');cv.width=3840;cv.height=2160;const x=cv.getContext('2d');
  /* drawn twice: the fonts inside the copy are ready only the second time */
  x.drawImage(im,0,0);await new Promise(r=>setTimeout(r,400));x.fillStyle='#050817';x.fillRect(0,0,3840,2160);x.drawImage(im,0,0);
  const blob=await new Promise(r=>cv.toBlob(r,'image/png'));if(!blob)throw 0;download(blob,`NYE2027-dashboard-${stamp()}.png`);toast('Picture saved')}
 catch{toast('This browser could not save the picture. Try Chrome or Edge.',7000)}};
areas();draw();setInterval(tick,200);""")
s=s.replace('@VERSION@',f"Version {sys.argv[1]}, {now.strftime('%b')} {now.day}, {now.year}, {now.strftime('%I:%M %p').lstrip('0')}")
b=re.search(r"const BUILD='([^']+)'",s)[1]
s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('menu.html','w').write(s);print(len(s))
