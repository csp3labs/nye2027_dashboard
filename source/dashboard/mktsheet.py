# in.html -> out.html: the charts read the totals of the chart data tool, from its "Save area totals" file or from the "Totals" tab of the sheet.
# Use: python3 mktsheet.py in.html out.html [totals.csv]      Only touches the chart code, so it can run after any other step.
# The csv has totals per area only (no site names).
import re,sys,json,hashlib
s=open(sys.argv[1]).read();trial=open(sys.argv[3],encoding='utf-8-sig').read() if len(sys.argv)>3 else ''
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- charts with real totals ---- */
.tfs em.tr{color:#ffc93d}.tfs em.tr::before{background:#ffc93d}.tf .pk.no{color:var(--soft)}.w.tf .rw.no b{color:var(--soft)}
'''+s[i:]
sub("""   SAMPLE DATA for now. To connect the source, let series(area, k) return the last 5 hours as [[time in milliseconds, value], ...], oldest first,
   with k: 0 = 4G traffic, 1 = 5G traffic (GB in 5 minutes), 2 = 4G users, 3 = 5G users, and set TF_SAMPLE to false */
let TF_SAMPLE=true;const STEP""","""   series(area, k) gives the last 5 hours as [[time in milliseconds, value], ...], oldest first, with k: 0 = 4G traffic, 1 = 5G traffic (GB in 5 minutes), 2 = 4G users, 3 = 5G users.
   Real totals come from the chart data tool, as a table with the columns Time, Area, 4G traffic GB, 5G traffic GB, 4G users, 5G users:
   TRAFFIC_SHEET: link of the "NYE dashboard totals" sheet; its "Totals" tab is read every TF_READ milliseconds. It must be shared as "Anyone with the link: Viewer".
   TRAFFIC_FILE: the same table as text, from "Save area totals (CSV)"; shown until the sheet has been read.
   TF_START: the event data begins here. As soon as one complete step from then on is in the sheet, everything before it is ignored and "Trial data" is no longer written.
   Without either, the charts show samples. As soon as one real row is there, no sample is shown any more: what is missing says "no data". */
const TRAFFIC_SHEET='https://docs.google.com/spreadsheets/d/1y7vVF4NSgIP_BvNw6Q66SHi3_kfRvGHNIbmTf6WhuMU/edit',TRAFFIC_FILE=@@FILE@@,TF_START=Date.parse('2026-12-31T09:00:00+08:00'),TF_READ=30000,TF_LATE=20*60000;
let TF_TRIAL=true,TF_SAMPLE=true;const STEP""".replace('@@FILE@@',json.dumps(trial,ensure_ascii=False).replace('</','<\\/')))
sub("const series=(area,k)=>{const end","const sampleSeries=(area,k)=>{const end")
# the store and the reader
sub("const hhmm=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Manila',hour","""/* the groups of each main location: MOA and MOA IBS take turns. The regions of BGC are inside its total and are not added again */
const TF_GROUPS=[['BGC'],['MOA','MOA IBS'],['Makati']],TF_COLS=['4G traffic GB','5G traffic GB','4G users','5G users'],TF={by:{},end:0,good:0,failed:false};
/* incomplete steps are left out, so that they do not draw as drops: a zero; users without traffic; and the first or last step of a run when its traffic is under PARTIAL of the step beside it. Gives the newest time that is left */
const PARTIAL=.6,fullSteps=by=>{let end=0;for(const o of Object.values(by)){for(const[a,b]of[[0,2],[1,3]]){const m=o[a];for(const x of[m,o[b]])for(const[t,n]of x)if(!n)x.delete(t);
 const cut=[...m].filter(([t,n])=>{const p=m.get(t-STEP),q=m.get(t+STEP);return(p===undefined)!==(q===undefined)&&n<PARTIAL*(p??q)}).map(x=>x[0]);cut.forEach(t=>m.delete(t));for(const t of[...o[b].keys()])if(!m.has(t))o[b].delete(t)}
 for(const x of o)for(const t of x.keys())if(t>end)end=t}return end};
/* t: rows of the table, the first one with the column names. Only known groups, times and numbers are kept */
const takeTotals=t=>{const H=t[0].map(h=>String(h).trim().toLowerCase()),c=n=>H.indexOf(n.toLowerCase()),T=c('Time'),A=c('Area'),K=TF_COLS.map(c),by={};if(T<0||A<0||K.includes(-1))throw new Error('other columns');let end=0;
 for(const r of t.slice(1)){const m=/^(20\\d\\d-\\d\\d-\\d\\d)[ T](\\d\\d:\\d\\d)/.exec(String(r[T]??'').trim()),g=String(r[A]??'').trim();if(!m||!(TF_GROUPS.flat().includes(g)||/^BGC Region [123]$/.test(g)))continue;
  const at=Date.parse(m[1]+'T'+m[2]+':00+08:00');if(!at)continue;const o=by[g]??=[new Map(),new Map(),new Map(),new Map()];
  K.forEach((i,k)=>{const v=String(r[i]??'').replace(/,/g,'').trim();if(/^\\d+(\\.\\d+)?$/.test(v)){o[k].set(at,+v);if(at>end)end=at}})}
 const part=f=>Object.fromEntries(Object.entries(by).map(([g,o])=>[g,o.map(m=>new Map([...m].filter(([t])=>f(t))))])),event=part(t=>t>=TF_START),e=fullSteps(event),use=e?event:part(t=>t<TF_START);end=e||fullSteps(use);if(end){TF_TRIAL=!e;TF.by=use;TF.end=end;TF_SAMPLE=false}return end>0};
const tfRows=(g,k)=>[...TF.by[g]?.[k]||[]].filter(x=>x[0]>=TF.end-SPAN*STEP&&x[0]<=TF.end).sort((a,b)=>a[0]-b[0]);
/* what the charts of one group show. All groups share the same hours; they start where the data starts, at most 5 hours back */
const series=(a,k,g)=>TF_SAMPLE?sampleSeries(a,k):tfRows(g,k);
const tfSpan=()=>{if(TF_SAMPLE){const e=Math.floor(now()/STEP)*STEP;return[e-SPAN*STEP,e]}let f=TF.end;for(const g of TF_GROUPS.flat())for(let k=0;k<4;k++)f=Math.min(f,tfRows(g,k)[0]?.[0]??f);return[f,TF.end]};
const tfDay=new Intl.DateTimeFormat('en-US',{timeZone:'Asia/Manila',month:'short',day:'numeric'});
const TID=/\\/d\\/([\\w-]+)/.exec(TRAFFIC_SHEET)?.[1];
const totalsTab=async()=>{if(window.claude?.use){const m=await window.claude.use('mcp');if(!m)throw new Error('no connector');const r=await m.callTool('Google Sheets','get_values',{spreadsheetId:TID,range:"'Totals'!A1:G2500"});let p=r.payload??r;if(typeof p==='string')p=JSON.parse(p);if(!Array.isArray(p?.values)){const c=r.content?.find(c=>c.type==='text');p=c?JSON.parse(c.text):p}if(!Array.isArray(p?.values))throw new Error('no values');return p.values}
 const base=`https://docs.google.com/spreadsheets/d/${TID}/gviz/tq?sheet=Totals&headers=1&_=${Date.now()}&tqx=out:`;
 try{const r=await fetch(base+'csv',{cache:'no-store',credentials:'omit',signal:AbortSignal.timeout(12000)}),t=await r.text();if(r.ok&&!/^\\s*</.test(t))return toRows(t)}catch{}
 return new Promise((ok,no)=>{const cb='tf'+Date.now(),el=document.createElement('script'),stop=(f,v)=>{clearTimeout(t);el.remove();window[cb]=()=>{};f(v)},t=setTimeout(()=>stop(no,new Error('timed out')),12000);window[cb]=d=>d?.status==='ok'?stop(ok,[d.table.cols.map(c=>c.label),...d.table.rows.map(r=>r.c.map(c=>c?String(c.v??''):''))]):stop(no,new Error('not shared'));el.onerror=()=>stop(no,new Error('blocked'));el.src=base+'json;responseHandler:'+cb;document.head.append(el)})};
/* the panels may still be opening */
const showTotals=()=>{booting?setTimeout(showTotals,300):traffic()};
/* after a failed read the last numbers stay */
const readTotals=async()=>{try{takeTotals(await totalsTab());TF.good=Date.now();TF.failed=false;showTotals()}catch{TF.failed=true}setTimeout(readTotals,TF_READ*(document.hidden?4:1))};
const totalsState=()=>!TID?TF_SAMPLE?['','Sample data']:['ok','From a file, to '+clockH(TF.end)]:TF.failed&&!TF.good?['bad','Cannot read the sheet']:TF.failed||now()-TF.end>TF_LATE&&!TF_SAMPLE?['bad','Newest data '+clockH(TF.end)]:TF_SAMPLE?['','Connected, no totals yet']:['ok','Data to '+clockH(TF.end)];
setTimeout(()=>{if(TRAFFIC_FILE)try{takeTotals(toRows(TRAFFIC_FILE));showTotals()}catch{}if(TID)readTotals()},0);
const hhmm=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Manila',hour""")
sub("many=n=>n.toLocaleString('en-US');","many=n=>n.toLocaleString('en-US'),tidy=(n,unit)=>many(unit&&n<100?Math.round(n*10)/10:Math.round(n));")
# points by time, and a new line after every break
sub("pathOf=(v,m,w,h)=>v.map(([,n],i)=>[i/(v.length-1)*w,h-n/m*h]),drawn=p=>'M'+p.map(q=>q.map(z=>z.toFixed(1)).join(' ')).join('L');",
"pathOf=(v,m,w,h,[a,b])=>v.map(([t,n])=>[b>a?(t-a)/(b-a)*w:w,h-(m?n/m*h:0),t]),xy=q=>q[0].toFixed(1)+' '+q[1].toFixed(1);\n/* a missing step breaks the line: a break is a gap, never a drop to zero. A single value between two breaks is a dot */\nconst runsOf=p=>p.reduce((o,q)=>{const l=o.at(-1);if(l&&q[2]-l.at(-1)[2]<=STEP)l.push(q);else o.push([q]);return o},[]),drawn=p=>runsOf(p).map(r=>'M'+r.map(xy).join('L')+(r.length<2?'h.01':'')).join(''),filled=(p,y)=>runsOf(p).map(r=>`M${r[0][0].toFixed(1)} ${y}L${r.map(xy).join('L')}L${r.at(-1)[0].toFixed(1)} ${y}Z`).join('');")
# view 1
sub("const tile1=(name,unit,k,v)=>{const p=peakOf(v),m=v[p][1],q=pathOf(v,m,wide1,52)","const tile1=(name,unit,k,v,sp)=>{if(!v.length)return`<section class=\"tile ch tf\" style=\"--c:${TF_C[k%2]}\" aria-label=\"${name}: no data\"><h3><u></u>${name}</h3><p class=\"pk no\"><b>–</b></p><p class=\"at\">no data yet</p><div class=\"name\">${name}<small>peak</small></div></section>`;const p=peakOf(v),m=v[p][1],q=pathOf(v,m,wide1,52,sp)")
sub("peak ${many(m)}${unit?' '+unit:''} at","peak ${tidy(m,unit)}${unit?' '+unit:''} at");sub("<b>${many(m)}</b>${unit}","<b>${tidy(m,unit)}</b>${unit}")
sub('<path d="${drawn(q)}L${wide1} 60L0 60Z" fill=','<path d="${filled(q,60)}" fill=')
# view 2
sub("const tile2=(name,unit,five,four)=>{const R=[['5G',five,TF_C[1]],['4G',four,TF_C[0]]].map(([n,v,c])=>({n,v,c,p:peakOf(v)})),m=Math.max(...R.map(r=>r.v[r.p][1]));for(const r of R){r.q=pathOf(r.v,m,wide2,136)",
"const tile2=(name,unit,five,four,sp)=>{const A=[['5G',five,TF_C[1]],['4G',four,TF_C[0]]].map(([n,v,c])=>({n,v,c,p:v.length?peakOf(v):-1})),R=A.filter(r=>r.p>=0),m=Math.max(...R.map(r=>r.v[r.p][1]));for(const r of R){r.q=pathOf(r.v,m,wide2,136,sp)")
sub("const g=R[1].y-R[0].y;if(Math.abs(g)<27)","const g=R.length>1?R[1].y-R[0].y:99;if(Math.abs(g)<27)")
sub('aria-label="${name}: ${R.map(r=>`${r.n} peak ${many(r.v[r.p][1])} at','aria-label="${name}: ${A.map(r=>r.p<0?r.n+\' no data\':`${r.n} peak ${tidy(r.v[r.p][1],unit)} at')
sub('${R.map(r=>`<div class="rw" style="--c:${r.c}"><u></u><span>${r.n}</span><b>${many(r.v[r.p][1])}</b><p class="at">at ${clockH(r.v[r.p][0])}</p></div>`)','${A.map(r=>r.p<0?`<div class="rw no" style="--c:${r.c}"><u></u><span>${r.n}</span><b>–</b><p class="at">no data yet</p></div>`:`<div class="rw" style="--c:${r.c}"><u></u><span>${r.n}</span><b>${tidy(r.v[r.p][1],unit)}</b><p class="at">at ${clockH(r.v[r.p][0])}</p></div>`)')
sub('.map(([x,y])=>[x,y+8])','.map(([x,y,t])=>[x,y+8,t])');sub('.map(([x,y])=>[x,y+10])','.map(([x,y,t])=>[x,y+10,t])')
# the strip and the turns: four tiles, then two wide ones, for each group of the location that has data
sub("tfView=1-tfView;traffic(true)","tfView++;traffic(true)")
i=s.index(" const v=[0,1,2,3].map(k=>series(a,k)),html=");j=s.index(" if(html===tfWas)return;tfWas=html;",i)
s=s[:i]+"""const G=TF_SAMPLE?[AREAS[a][0]]:TF_GROUPS[a].filter((g,i)=>!i||TF.by[g]?.some(m=>m.size)),n=tfView%(G.length*2),g=G[n>>1],wide=n%2,sp=tfSpan();
 const v=[0,1,2,3].map(k=>series(a,k,g)),last=Math.max(0,...v.map(x=>x.at(-1)?.[0]||0)),late=!TF_SAMPLE&&now()-last>TF_LATE,asOf=!last?'no data yet':`as of ${clockH(last)}${!TF_SAMPLE&&(TF_TRIAL||late)&&tfDay.format(last)!==tfDay.format(now())?', '+tfDay.format(last):''}`,note=TF_SAMPLE?'<em>Sample data</em>':TF_TRIAL?'<em class="tr">Trial data</em>':late&&last?'<em class="tr">No newer data</em>':'';
 const html=`<div class="tfs"><b>${PIN}${g}</b><span>${asOf}</span>${note}</div>${hideButton('charts')}`+(wide?tile2('Traffic','GB',v[1],v[0],sp)+tile2('Users','',v[3],v[2],sp):tile1('4G traffic','GB',0,v[0],sp)+tile1('5G traffic','GB',1,v[1],sp)+tile1('4G users','',2,v[2],sp)+tile1('5G users','',3,v[3],sp));
"""+s[j:]
sub("  ['Video feed',LINK.video","  ...(TID||!TF_SAMPLE?[['Traffic data',...totalsState()]]:[]),['Video feed',LINK.video")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open(sys.argv[2],'w').write(s)
