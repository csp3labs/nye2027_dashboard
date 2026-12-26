p=open('mkpan.py').read();html=p[p.index("html=r'''")+9:p.index("</body></html>'''")+14]
def cutout(s,a,b): 
    i=s.index(a);return s[i:s.index(b,i)]
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a);return s.replace(a,b)
# ---- shared panel css ----
css='.ph{container-type:inline-size}\n'+cutout(html,'.case{position','.z{position')
css+='''.bar{flex:none;height:9.5cqw;display:flex;justify-content:space-between;align-items:center;padding:0 1.4cqw;line-height:1.18;white-space:nowrap}.bar i{display:none}.bar time{font-size:3.6cqw;font-weight:600;line-height:1.35}.bar time span{display:block}.sig{display:flex;align-items:center;gap:2.8cqw;font-weight:800}.sig dl{display:grid;grid-template-columns:auto auto;align-items:baseline;column-gap:1.8cqw;font-size:4.2cqw;line-height:1.3}.sig dt{font-weight:500;color:#c3d0ff}.sig dd{text-align:right}.sig svg{width:8.3cqw;height:7.6cqw;overflow:visible}.sig text{font:800 10px "Red Hat Display","Segoe UI",sans-serif;letter-spacing:-.2px;fill:#fff}
.hd{flex:none;display:flex;justify-content:space-between;align-items:center}.op{width:36.5cqw;height:14.4cqw}.op img{object-position:left center;filter:drop-shadow(0 .5cqw 1cqw rgba(0,0,0,.45))}.hd div{text-align:right;font-size:6.6cqw;font-weight:600;line-height:1.12;white-space:nowrap}.hd div em{font-style:normal;font-weight:500;color:#c3d0ff}.hd div span{display:flex;align-items:center;justify-content:flex-end;gap:1.2cqw}.hd svg{width:6.4cqw;height:7.4cqw;fill:#fff}
/* tinted glass in the operator's own colour. --g1 to --g3 tint the glass from top to bottom, --lit is the bright edge, --br the brand colour */
.t-smart{--g1:0,118,62;--g2:0,62,40;--g3:0,30,24;--br:#12a355;--lit:#a5f7c4;--glow:18,190,98}.t-globe{--g1:22,72,205;--g2:12,38,128;--g3:6,18,70;--br:#1f5cf0;--lit:#a9c8ff;--glow:48,108,255}.t-dito{--g1:172,14,40;--g2:92,8,28;--g3:42,4,18;--br:#e01f3d;--lit:#ffb3bd;--glow:240,40,72}
/* phone body: metal frame, black bezel, then the glass screen. Buttons sit on the right, as on a Galaxy */
.case{padding:2.7cqw;border-radius:13cqw;background:none;box-shadow:0 0 calc(54*var(--u)) rgba(var(--glow),.55),0 calc(16*var(--u)) calc(36*var(--u)) rgba(0,0,0,.6)}
.case::before,.case::after{content:"";position:absolute;pointer-events:none;-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
.case::before{inset:0;padding:1.25cqw;border-radius:13cqw;background:linear-gradient(transparent 10.6%,rgba(0,0,0,.5) 10.6% 11.3%,transparent 11.3% 88.7%,rgba(0,0,0,.5) 88.7% 89.4%,transparent 89.4%),linear-gradient(100deg,#f4f6fb,var(--metal) 7%,#fff 15%,var(--metal) 34%,var(--steel) 58%,var(--metal) 82%,#fff 93%,var(--steel))}
.case::after{inset:1.1cqw;padding:1.7cqw;border-radius:11.9cqw;background:#04050a}
.btn{position:absolute;right:-1cqw;width:1.5cqw;border-radius:0 .7cqw .7cqw 0;background:linear-gradient(90deg,var(--steel),#fff 55%,var(--metal));box-shadow:0 .4cqw 1cqw rgba(0,0,0,.5)}.btn.vol{top:21%;height:15%}.btn.pow{top:41%;height:8.5%}
.home{position:absolute!important;left:50%;bottom:1.5cqw;width:31cqw;height:1cqw;translate:-50% 0;border-radius:1cqw;background:rgba(255,255,255,.9)}
.t-smart{--metal:#9fc7b0;--steel:#3d6350}.t-globe{--metal:#a6b9dc;--steel:#3f5486}.t-dito{--metal:#dcaab1;--steel:#7a3a45}
.scn{position:relative;border-radius:10.3cqw;padding:0 3.4cqw 4.4cqw;--lab:color-mix(in srgb,var(--lit) 55%,#fff);background:linear-gradient(168deg,rgba(var(--g1),.8),rgba(var(--g2),.84) 34%,rgba(var(--g3),.88));backdrop-filter:blur(calc(13*var(--u))) saturate(1.5);-webkit-backdrop-filter:blur(calc(13*var(--u))) saturate(1.5)}.scn>*{position:relative}
/* the sheen across the glass, then the lit rim */
.scn::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:linear-gradient(118deg,rgba(255,255,255,.2),rgba(255,255,255,.05) 21%,transparent 21.3% 58%,rgba(255,255,255,.055) 58.3% 71%,transparent 71.3%),radial-gradient(90% 26% at 50% 100%,rgba(var(--glow),.34),transparent);box-shadow:inset 0 1.2cqw 2.4cqw rgba(255,255,255,.22),inset 0 0 7cqw rgba(var(--glow),.38)}
.scn::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;box-shadow:inset 0 0 0 .3cqw rgba(255,255,255,.16)}
/* dark strip behind the date, readings and signal bars, edge to edge */
.case .bar{height:15.4cqw;margin:0 -3.4cqw;padding:1.6cqw 4.8cqw 1.2cqw;border-radius:10.3cqw 10.3cqw 0 0;background:rgba(3,6,18,.8);border-bottom:.45cqw solid rgba(255,255,255,.3)}
/* front camera */
.case .bar i{display:block;position:absolute;left:50%;top:50%;width:4cqw;height:4cqw;translate:-50% -50%;border-radius:50%;background:radial-gradient(circle at 38% 34%,#7f9cff 0 7%,#1c2a5e 16%,#070a18 46%,#000 62%);box-shadow:0 0 0 .4cqw rgba(255,255,255,.17)}
.case :is(.sig dt,.hd div em){color:var(--lab)}.case .a>div:not(.nm){border-top-color:rgba(255,255,255,.24)}.case .st{background:rgba(255,255,255,.13);box-shadow:inset 0 0 0 .35cqw rgba(255,255,255,.22)}.case .st.bad{box-shadow:0 0 0 .7cqw #fff}
.case .tl{box-shadow:0 .8cqw 2cqw rgba(0,0,0,.3)}
/* DL, UL, RTT tags: 40% smaller than the number, on the same baseline */
.vt{flex:none;font-weight:700;line-height:1;letter-spacing:0;font-size:.6em}.a .v.d,.a .e .v{align-items:baseline}.a .v.d{gap:1.6cqw!important}.a .e .v{gap:1.4cqw}/* Mbps starts where the download numbers start: past the logo column and a hidden DL tag of the same size */
.key{gap:1.6cqw!important;justify-content:flex-start!important;padding-left:30.2cqw}.key b{visibility:hidden;font-size:8.4cqw;font-weight:700;line-height:0}.key .pg{margin-left:auto!important}
/* second line of a row: upload, its sparkline, ping at the right edge */
.a .e{display:grid!important;grid-template-columns:minmax(18.8cqw,auto) minmax(0,1fr) minmax(17.5cqw,auto);align-items:center;gap:1.4cqw!important}.a .e .pg{justify-content:flex-end}.a .sp.u{grid-area:auto;height:6cqw!important;margin:0 2.4cqw 0 0}.sp.u i{width:2.7cqw;height:2.7cqw;box-shadow:0 0 2cqw var(--ul)}
/* download bold, upload and ping regular */
.a .v.d{font-size:14cqw!important;font-weight:900}.a .e .v{font-size:7.6cqw!important;font-weight:400;letter-spacing:-.01em}.a .tl{height:24cqw!important;width:28cqw!important;padding:1.1cqw;border-radius:4cqw}.tl.full img{scale:1.2}.a>div:not(.nm,.k){grid-template-columns:28cqw auto minmax(0,1fr)!important;row-gap:1cqw!important}.a .sp{height:11cqw!important}
'''
css+=cutout(html,'img{display:block','.unit{')
css+=cutout(html,'/* one colour each','/* B */').replace('.key em{font-style:normal;margin-right:auto}','')
css+='''/* apps on the left, services on the right: the result first, large, then the icons it covers */
.two{flex:none;display:grid;grid-template-columns:1fr 1fr;gap:2cqw;margin:0 -1.4cqw}.st{border-radius:4.4cqw;background:rgba(110,150,255,.18);overflow:hidden}
.st p{display:flex;align-items:center;justify-content:center;gap:1.2cqw;height:11.2cqw;font-size:8.8cqw;font-weight:900;letter-spacing:-.02em;line-height:1;background:#2fdc8b;color:#04231a;white-space:nowrap}.st.bad p{background:#d3233a;color:#fff}.st p svg{width:7cqw;height:7cqw;fill:none;stroke:currentColor;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}.st p svg.fc{width:9cqw;height:9cqw;stroke-width:4.6;margin-left:1.4cqw}
.st ul{display:grid;grid-template-columns:repeat(4,1fr);gap:1cqw;padding:1.7cqw 1.2cqw 1.8cqw}.st li img{object-fit:cover}.st li.pad img{object-fit:contain}.st li.trim img{scale:1.09}.st li{position:relative;aspect-ratio:1}.st li span{display:block;height:100%;border-radius:22%;overflow:hidden;background:#fff}.st li svg{display:block;width:100%}.st .pad span{padding:.4cqw}.st .no span{opacity:.4}.st .no::after{content:"";position:absolute;inset:-.5cqw;border:.9cqw solid #ff4a5e;border-radius:26%}
'''
css=css.replace('.a{display:grid;grid-template-rows:7.4cqw repeat','.a{display:grid;grid-template-rows:7.6cqw repeat')
# ---- shared panel script ----
js='''/* when each location was tested: date and time shown at the top of the phone */
const WHEN=['2026-12-23T18:40:00+08:00','2026-12-23T17:55:00+08:00','2026-12-23T17:10:00+08:00','2026-12-23T16:30:00+08:00','2026-12-23T15:45:00+08:00'].map(Date.parse);
/* radio details for each location, in the order Smart, Globe, DITO: [technology, RSRP in dBm, SINR in dB, PCI]. Technology can be 5G, NR, 4G or LTE. Leave a value empty when it was not recorded */
const RADIO=[[['5G',-84,17,214],['5G',-90,10,26],['4G',-97,6,371]],[['5G',-88,14,215],['5G',-86,16,27],['4G',-104,2,372]],[['5G',-93,9,218],['4G',-101,4,31],['5G',-95,8,375]],[['5G',-99,5,221],['5G',-94,9,34],['5G',-112,-3,378]],[['5G',-81,19,226],['5G',-89,12,38],['5G',-92,10,380]]];
'''
js2='''const PIN='<svg viewBox="0 0 24 28" aria-hidden="true"><path fill-rule="evenodd" d="M12 0a11 11 0 0 1 11 11c0 7-7 13-11 17C8 24 1 18 1 11A11 11 0 0 1 12 0zm0 6.500a4.500 4.500 0 1 0 0 9 4.500 4.500 0 0 0 0-9z"/></svg>',YES='<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M7 26l12 12L41 11"/></svg>',NO='<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M11 11l26 26M37 11L11 37"/></svg>';
const dayOf=new Intl.DateTimeFormat('en-US',{timeZone:'Asia/Manila',month:'short',day:'numeric'}),timeOf=new Intl.DateTimeFormat('en-US',{timeZone:'Asia/Manila',hour:'numeric',minute:'2-digit'});
const logo=t=>`<span class="tl${t==='Ookla'?' full':''}"><img src="${LOGO[t]}" alt="${t}"></span>`;
'''
js2+=cutout(html,'/* last 8 download','const KEY=').replace('OPS.indexOf(o.name)*40+i*11','OPS.indexOf(o.name)*40+loc*7+i*11')
js2+='''/* DL, UL and RTT tags beside their numbers; the key has the units only */
const VT=t=>`<b class="vt">${t}</b>`;
const KEY=`<div class="key"><b aria-hidden="true">DL</b>Mbps<span class="pg">ms</span></div>`;
/* a tile counts what failed: 1/4 and a sad face, or ALL OK */
const SAD='<svg class="fc" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20"/><path d="M17 18v2M31 18v2M15.500 34c2-4 5-6 8.500-6s6.500 2 8.500 6"/></svg>';
const state=(n,a)=>{const k=a.filter(x=>x[1]).length,all=k===a.length;return`<div class="st${all?'':' bad'}" role="group" aria-label="${n}: ${all?'all OK':`${a.length-k} of ${a.length} failed, ${a.filter(x=>!x[1]).map(x=>x[0]).join(', ')}`}"><p>${all?YES+'ALL OK':(a.length-k)+'/'+a.length+SAD}</p><ul>${a.map(([t,y])=>`<li class="${y?'':'no'}${/TikTok|YouTube|VoLTE/.test(t)?' pad':/Facebook|Viber/.test(t)?' trim':''}"><span>${t==='SMS'?SMS:`<img src="${LOGO[t]}" alt="${t}">`}</span></li>`).join('')}</ul></div>`};
/* same limits as the ASEAN dashboard: 4 bars from -90, 3 from -100, 2 from -110, 1 from -120 dBm */
const sigBars=(v,t)=>{const n=parseFloat(v),L=isNaN(n)?0:n>=-90?4:n>=-100?3:n>=-110?2:n>=-120?1:0,c=n>=-100?'#2fdc8b':n>=-110?'#ff9d3c':'#ff4a5e';return`<svg viewBox="0 0 21.6 19.8" role="img" aria-label="${t}, signal ${L} of 4 bars"><text x="7.6" y="7" text-anchor="middle">${t}</text>${[4.4,8,11.6,16.4].map((h,i)=>`<rect x="${i*6.05}" y="${19.8-h}" width="3.5" height="${h}" rx="1.75" fill="${i<L?c:'rgba(255,255,255,.34)'}"/>`).join('')}</svg>`},has=v=>v===''||v==null?'–':v;
const RAD=(o,loc)=>RADIO[loc][OPS.indexOf(o.name)],tech=t=>/NR|5G/i.test(t)?'5G':/LTE|4G/i.test(t)?'4G':has(t);
const signal=([t,r,s])=>`<div class="sig"><dl><dt>RSRP</dt><dd>${has(r)}</dd><dt>SINR</dt><dd>${has(s)}</dd></dl>${sigBars(r,tech(t))}</div>`;
/* one operator, one phone */
const panel=(o,loc)=>`<div class="case t-${o.name.toLowerCase()}"><i class="btn vol"></i><i class="btn pow"></i><div class="scn"><div class="bar"><time><span>${dayOf.format(WHEN[loc])}</span><span>${timeOf.format(WHEN[loc])}</span></time><i></i>${signal(RAD(o,loc))}</div><div class="hd"><h3 class="op"><img src="${LOGO[o.name]}" alt="${o.name}"></h3><div><span>${PIN}${LOCS[loc]}</span><em>PCI</em> ${has(RAD(o,loc)[3])}</div></div>
 <div class="a grow"><div class="k">${KEY}</div>${o.speed.map((r,i)=>`<div class="row">${logo(r.test)}<div class="v d dl">${VT('DL')}${r.down}</div>${spark(past(o,i,loc),r.test)}<div class="e"><div class="v ul">${VT('UL')}${r.up}</div>${spark(past(o,i,loc,"up"),r.test,"up")}<div class="v pg">${VT('RTT')}${r.ping}</div></div></div>`).join('')}</div><div class="two">${state('Apps',o.apps.slice(0,4))}${state('Services',o.apps.slice(4))}</div><i class="home"></i></div></div>`;
'''
def J(a,b,n):
    global js2
    assert js2.count(a)==n,(js2.count(a),a);js2=js2.replace(a,b)
J('past=(o,i)=>','past=(o,i,loc,m="down")=>',1);J('o.speed[i].down','o.speed[i][m]',2);J('loc*7+i*11','loc*7+i*11+(m==="up"?500:0)',1)
J('spark=(v,t)=>','spark=(v,t,m="down")=>',1);J('<div class="sp"','<div class="sp${m==="up"?" u":""}"',1);J('${t} download, last','${t} ${m==="up"?"upload":"download"}, last',1);J('fill="#63daff"','fill="var(--${m==="up"?"ul":"dl"})"',1);J('stroke="#63daff"','stroke="var(--${m==="up"?"ul":"dl"})"',1)
l=open('lay.html').read()
data=cutout(l,'const LOCS=','const CHAT=')+js;ic=cutout(l,'const G=','const $=')
import re
ic='\n'.join(x for x in ic.split('\n') if not x.startswith('const BARS='))
# ---- page 1: the panel for all three operators ----
head=cutout(html,'<!DOCTYPE','.ph{position');head=head.replace("NYE 2027 operator panel","NYE 2027 operator panel")
page=head+'.ph{position:relative}\n'+css+'''</style></head><body><main class="page" id="page"></main>
<script>
{
/* ============ SAMPLE DATA: replace with the live sheet ============ */
'''+data+'/* ================================================================== */\n'+ic+js2+'''let loc=0;const page=document.querySelector('#page');
function draw(){page.innerHTML=OPS.map(n=>`<h2>${n}</h2>`).join('')+DATA[loc].ops.map(o=>`<article class="ph" aria-label="${o.name}">${panel(o,loc)}</article>`).join('')+`<div class="ctl">${LOCS.map((n,i)=>`<button data-l="${i}" aria-pressed="${i===loc}">${n}</button>`).join('')}<span>Sample data</span></div>`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-l]');if(b){loc=+b.dataset.l;draw()}});draw();
}
</script></body></html>'''
page=page.replace('#ff6ab0','#ff92cb');page=page.replace('background:radial-gradient(60% 60% at 50% 50%,#1a2a6c,transparent)}','background:linear-gradient(rgba(5,8,23,.62),rgba(5,8,23,.3) 40%,rgba(5,8,23,.72)),url(/*CITY*/) center/cover}',1).replace('.ctl button{','.ctl button{background:rgba(8,14,40,.75);',1)
assert '/*CITY*/' in page
# Small windows: lay the page out at 1920 x 1080 and shrink it as one picture, so a browser's minimum text size cannot swell the small text
FIT='''<script>
(()=>{const st=document.querySelector('#page,#screen'),fit=()=>{const k=Math.min(innerWidth/1920,innerHeight/1080),small=k>0&&k<.75;document.documentElement.style.setProperty('--u',small?'1px':'min(100vw/1920,100vh/1080)');st.style.scale=small?k:''};addEventListener('resize',fit);fit()})();
</script></body>'''
assert page.count('</body>')==1
page=page.replace('</body>',FIT)
open('pan.html','w').write(page)
# ---- page 2: the dashboard layout with this panel in the carousel ----
i=l.index('.case{position');j=l.index('/* phone at the side');l=l[:i]+css.split('\n',1)[1]+l[j:]
i=l.index('/* phone at the side');j=l.index('/* charts */');l=l[:i]+'''/* phone at the side: operator, test logo and download only, so the numbers stay large */
.ph:not([data-at="0"]) :is(.sig,.two,.e,.sp,.k,.bar time,.hd div,.d svg){display:none!important}.ph:not([data-at="0"]) .bar{height:10cqw;padding:0;justify-content:center}.ph:not([data-at="0"]) .bar i{width:5.4cqw;height:5.4cqw}.ph:not([data-at="0"]) .op{width:100%;height:22cqw;padding:1cqw 5cqw}.ph:not([data-at="0"]) .op img{object-position:center}
.ph:not([data-at="0"]) .a{grid-template-rows:repeat(3,minmax(0,1fr))}.ph:not([data-at="0"]) .a>div.row:not(.nm,.k){grid-template:"w d"/41cqw 1fr!important;column-gap:0}.ph:not([data-at="0"]) .a .tl{width:40cqw!important;height:33cqw!important;padding:2cqw;border-radius:5.4cqw}.ph:not([data-at="0"]) .a .v.d{font-size:23cqw!important;justify-content:flex-end}
'''+l[j:]
l=sub(l,'--dito:#e8693a}','--dito:#e8693a;--dl:#63daff;--ul:#ff92cb;--pg:#ffe066}')
i=l.index('svg.g{flex:none');j=l.index('\n',i);l=l[:i]+'svg.g{flex:none;width:calc(34*var(--u));height:calc(34*var(--u));fill:none;stroke:currentColor;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}'+l[j:]
i=l.index('.key{position:absolute');j=l.index('\n',i);l=l[:i]+'.unit{position:absolute;right:calc(26*var(--u));top:calc(22*var(--u));display:flex;align-items:center;gap:calc(6*var(--u));letter-spacing:-.02em}'+l[j:]
l=sub(l,'<ul class="key" id="key"></ul>','<div class="unit" id="unit"></div>')
i=l.index("$('#key').innerHTML");j=l.index('\n',i);l=l[:i]+"$('#unit').innerHTML=`<span class=\"dl\" style=\"display:flex\">${ICO.down}</span>Mbps`;"+l[j:]
i=l.index('function phones()');j=l.index('\n',i);l=l[:i]+"function phones(){$('#phones').innerHTML=DATA[loc].ops.map((o,i)=>`<article class=\"ph\" data-i=\"${i}\" aria-label=\"${o.name}\">${panel(o,loc)}</article>`).join('')}"+l[j:]
i=l.index('const LOCS=');j=l.index('const CHAT=');l=l[:i]+data+l[j:]
i=l.index('const G=');j=l.index('const $=');l=l[:i]+ic+js2+l[j:]
i=l.index("const clock=");j=l.index('\n',i);l=l[:i]+l[j+1:]
l=sub(l,";document.querySelectorAll('.clk').forEach(e=>e.textContent=clock.format(Date.now()))",'')
l=sub(l,'<h3>${t} <small>${u}</small></h3>','<h3><span class="${c}">${t}</span> <small>${u}</small></h3>');l=sub(l,'const bars=(t,k,u)=>','const bars=(t,k,u,c)=>')
l=sub(l,"bars('Download','down','Mbps')+bars('Upload','up','Mbps')+bars('Ping','ping','ms')","bars('Download','down','Mbps','dl')+bars('Upload','up','Mbps','ul')+bars('RTT','ping','ms','pg')");l=sub(l,'<h3>Download today</h3>','<h3 class="dl" style="letter-spacing:-.045em">Download today</h3>')
l=sub(l,'--dito:#e8693a','--dito:#f0566a')
assert l.count('url(/*CITY*/)')==1
l=l.replace('url(/*CITY*/)','var(--city)');l=l.replace(':root{',':root{--city:url(/*CITY*/);',1)
l=sub(l,'.main{grid-area:main;background:radial-gradient(60% 70% at 50% 50%,#1c2f7a,#0b1434 70%,#080e27) padding-box,','.main{grid-area:main;background:linear-gradient(rgba(6,10,30,.66),rgba(6,10,30,.24) 34% 70%,rgba(6,10,30,.72)) padding-box,var(--city) 50% 40%/cover padding-box,')
assert l.count('</body>')==1
l=l.replace('</body>',FIT)
open('lay2.html','w').write(l)
