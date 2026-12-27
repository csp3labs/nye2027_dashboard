# ping.html -> traf.html: the four charts show 4G and 5G traffic and users per main location, in two alternating views. Runs after mkping.py, before mkmobile.py
import re,hashlib
s=open('ping.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- 4G and 5G traffic and users ---- */
.charts{grid-template-rows:calc(36*var(--u)) minmax(0,1fr);row-gap:calc(8*var(--u))}.mob .charts{grid-template-rows:calc(40*var(--u));grid-auto-rows:auto;row-gap:calc(12*var(--u))}
.tfs{grid-column:1/-1;display:flex;align-items:center;gap:calc(12*var(--u));font-size:calc(26*var(--u));font-weight:600;color:var(--soft);white-space:nowrap}
.tfs b{display:flex;align-items:center;gap:calc(8*var(--u));height:calc(36*var(--u));padding:0 calc(16*var(--u)) 0 calc(12*var(--u));border-radius:calc(18*var(--u));background:#6a2fe0;color:#fff;font-weight:800}.tfs b svg{width:calc(18*var(--u));height:calc(23*var(--u));fill:#fff}
.tfs em{font-style:normal;margin-left:auto;display:flex;align-items:center;gap:calc(10*var(--u))}.tfs em::before{content:"";width:calc(14*var(--u));height:calc(14*var(--u));border-radius:50%;background:#7f8db8}
.blocks .tfs{visibility:hidden}.mob .tfs{font-size:calc(23*var(--u))}
.ch.w{grid-column:span 2}.mob .ch{height:calc(200*var(--u))}
.tf h3{display:flex;align-items:center;gap:calc(9*var(--u));line-height:calc(34*var(--u))}.tf h3 small{font-size:calc(25*var(--u))}
.tf u{flex:none;width:calc(16*var(--u));height:calc(16*var(--u));border-radius:calc(5*var(--u));background:var(--c)}
.tf .pk{display:flex;height:calc(48*var(--u));align-items:baseline;gap:calc(6*var(--u));font-size:calc(26*var(--u));font-weight:700;line-height:calc(48*var(--u));white-space:nowrap}.tf .pk b{font-size:calc(50*var(--u));font-weight:900;letter-spacing:-.03em}
.tf .at{font-size:calc(24*var(--u));font-weight:600;line-height:calc(25*var(--u));color:var(--soft);white-space:nowrap}
.tf svg{position:absolute;overflow:visible}.ch:not(.w).tf svg{left:calc(18*var(--u));bottom:calc(10*var(--u));width:calc(216*var(--u));height:calc(60*var(--u))}
.w.tf svg{right:calc(18*var(--u));bottom:calc(16*var(--u));width:calc(262*var(--u));height:calc(150*var(--u))}.w.tf text{font:700 25px "Red Hat Display";fill:#fff}
.w.tf .rw{display:grid;grid-template-columns:auto auto 1fr;align-items:center;column-gap:calc(9*var(--u));width:max-content}.w.tf .rw span{font-size:calc(26*var(--u));font-weight:700}.w.tf .rw b{font-size:calc(44*var(--u));font-weight:900;letter-spacing:-.03em;line-height:calc(44*var(--u))}.w.tf .rw .at{grid-column:2/-1}
'''+s[i:]
# the old charts go
a=s.index('const bars=(t,k,u,c)=>');b=s.index('/* ============ NEW RESULTS',a)
s=s[:a]+'''/* ============ 4G AND 5G TRAFFIC AND USERS ============
   One value every 5 minutes for each main location (BGC, MOA, Makati, each the sum of its sites). The charts follow the main location now on screen.
   SAMPLE DATA for now. To connect the source, let series(area, k) return the last 5 hours as [[time in milliseconds, value], ...], oldest first,
   with k: 0 = 4G traffic, 1 = 5G traffic (GB in 5 minutes), 2 = 4G users, 3 = 5G users, and set TF_SAMPLE to false */
let TF_SAMPLE=true;const STEP=300000,SPAN=60,TF_TOP=[[418,612,18420,12640],[506,547,24180,11910],[264,331,9860,6240]],TF_C=['#17a98f','#a07cff'];
/* a usual day, hour by hour from midnight, in percent of the evening's peak */
const TF_DAY=[78,58,40,28,23,24,31,41,51,59,65,70,75,72,70,72,76,81,86,91,95,97,95,89];
const series=(area,k)=>{const end=Math.floor(now()/STEP)*STEP;return Array.from({length:SPAN+1},(_,i)=>{const t=end-(SPAN-i)*STEP,h=((t+288e5)/36e5)%24,g=(h+23.95-k*.12)%24,j=Math.floor(g),w=(TF_DAY[j]+(TF_DAY[(j+1)%24]-TF_DAY[j])*(g-j))/100,x=Math.sin(t/STEP%9973*12.9+area*7.3+k*3.1)*43758.5;return[t,Math.round(TF_TOP[area][k]*(w+(x-Math.floor(x))*.03))]})};
const hhmm=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Manila',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}),clockH=t=>hhmm.format(t).replace(':','')+'H',many=n=>n.toLocaleString('en-US');
/* the highest value so far, and its place in the row */
const peakOf=v=>v.reduce((p,q,i)=>q[1]>v[p][1]?i:p,0),pathOf=(v,m,w,h)=>v.map(([,n],i)=>[i/(v.length-1)*w,h-n/m*h]),drawn=p=>'M'+p.map(q=>q.map(z=>z.toFixed(1)).join(' ')).join('L');
const dot=q=>`<circle cx="${q[0].toFixed(1)}" cy="${q[1].toFixed(1)}" r="8" fill="#fff" stroke="#0a1130" stroke-width="3"/>`;
/* view 1: four tiles, the peak over its curve */
const tile1=(name,unit,k,v)=>{const p=peakOf(v),m=v[p][1],q=pathOf(v,m,214,52).map(([x,y])=>[x,y+8]);return`<section class="tile ch tf" style="--c:${TF_C[k%2]}" aria-label="${name}: peak ${many(m)}${unit?' '+unit:''} at ${clockH(v[p][0])}"><h3><u></u>${name}</h3><p class="pk"><b>${many(m)}</b>${unit}</p><p class="at">peak at ${clockH(v[p][0])}</p><svg viewBox="0 0 216 60" aria-hidden="true"><path d="${drawn(q)}L214 60L0 60Z" fill="${TF_C[k%2]}" fill-opacity=".24"/><path d="${drawn(q)}" fill="none" stroke="${TF_C[k%2]}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><path d="M${q[p][0].toFixed(1)} ${q[p][1].toFixed(1)}V60" stroke="#fff" stroke-width="2" stroke-dasharray="4 5"/>${dot(q[p])}</svg><div class="name">${name}<small>peak</small></div></section>`};
/* view 2: two wide tiles, 5G against 4G */
const tile2=(name,unit,five,four)=>{const R=[['5G',five,TF_C[1]],['4G',four,TF_C[0]]].map(([n,v,c])=>({n,v,c,p:peakOf(v)})),m=Math.max(...R.map(r=>r.v[r.p][1]));for(const r of R){r.q=pathOf(r.v,m,216,136).map(([x,y])=>[x,y+10]);r.y=r.q.at(-1)[1]+9}
 const g=R[1].y-R[0].y;if(Math.abs(g)<27){const d=(27-Math.abs(g))/2*(g<0?-1:1);R[1].y+=d;R[0].y-=d}
 return`<section class="tile ch w tf" aria-label="${name}: ${R.map(r=>`${r.n} peak ${many(r.v[r.p][1])} at ${clockH(r.v[r.p][0])}`).join(', ')}"><h3>${name}<small>peak${unit?' in '+unit:''}</small></h3>${R.map(r=>`<div class="rw" style="--c:${r.c}"><u></u><span>${r.n}</span><b>${many(r.v[r.p][1])}</b><p class="at">at ${clockH(r.v[r.p][0])}</p></div>`).join('')}<svg viewBox="0 0 262 150" aria-hidden="true"><path d="M0 149H216" stroke="#35529f" stroke-width="2"/>${R.map(r=>`<path d="${drawn(r.q)}" fill="none" stroke="${r.c}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`).join('')}${R.map(r=>dot(r.q[r.p])+`<text x="226" y="${r.y.toFixed(1)}">${r.n}</text>`).join('')}</svg><div class="name">${name}<small>4G and 5G</small></div></section>`};
const TF_TURN=12000;let tfView=0,tfArea=-1,tfTimer=0,tfWas='';
/* the location and the time stand once, above the charts */
function traffic(fade=false){const a=areaOf(loc),moved=a!==tfArea;if(moved){tfView=0;tfArea=a;clearInterval(tfTimer);tfTimer=setInterval(()=>{if(booting||!timer||document.hidden)return;tfView=1-tfView;traffic(true)},TF_TURN)}
 const v=[0,1,2,3].map(k=>series(a,k)),html=`<div class="tfs"><b>${PIN}${AREAS[a][0]}</b><span>as of ${clockH(Math.max(...v.map(x=>x.at(-1)[0])))}</span>${TF_SAMPLE?'<em>Sample data</em>':''}</div>`+(tfView?tile2('Traffic','GB',v[1],v[0])+tile2('Users','',v[3],v[2]):tile1('4G traffic','GB',0,v[0])+tile1('5G traffic','GB',1,v[1])+tile1('4G users','',2,v[2])+tile1('5G users','',3,v[3]));
 if(html===tfWas)return;tfWas=html;const box=$('#charts');box.innerHTML=html;if((fade||moved)&&!booting&&!matchMedia('(prefers-reduced-motion:reduce)').matches)for(const e of box.querySelectorAll('.ch'))e.animate([{opacity:0},{opacity:1}],{duration:600,easing:'ease-out'})}
setInterval(()=>{if(!booting)traffic()},20000);
'''+s[b:]
sub("$('#charts').innerHTML=bars('Download','down','Mbps','dl')+bars('Upload','up','Mbps','ul')+bars('PING','ping','ms','pg')+line()}","traffic()}")
sub("const goTo=l=>{loc=l;draw();if(!matchMedia('(prefers-reduced-motion:reduce)').matches)$('#charts').animate([{opacity:.15},{opacity:1}],{duration:700,easing:'ease-out'})};","const goTo=l=>{loc=l;draw()};")
for n,(o,w) in enumerate([('Download','4G traffic'),('Upload','5G traffic'),('PING','4G users'),('Download today','5G users')],1):
    sub(f"['.ch:nth-child({n})','{o}',600,'up']",f"['.ch:nth-of-type({n})','{w}',600,'up']")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('traf.html','w').write(s);print(len(s))
