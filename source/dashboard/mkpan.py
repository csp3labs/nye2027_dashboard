l=open('lay.html').read()
js=l[l.index('const LOCS='):l.index('const CHAT=')]
ic=l[l.index('const G='):l.index('const $=')]
html=r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>NYE 2027 operator panel</title>
<style>
@font-face{font-family:"Red Hat Display";src:url(/*FONT*/) format("woff2");font-weight:300 900}
:root{--u:min(100vw/1920,100vh/1080);--dl:#63daff;--ul:#ff6ab0;--pg:#ffe066;--soft:#c3d0f5}
*{box-sizing:border-box;margin:0;padding:0}ul{list-style:none}[hidden]{display:none!important}
html,body{height:100%;overflow:hidden;background:#050817}
body{color:#fff;font:600 calc(28*var(--u))/1.2 "Red Hat Display","Segoe UI",system-ui,sans-serif;font-variant-numeric:tabular-nums}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}:focus-visible{outline:2px solid #fff;outline-offset:3px}
.page{position:fixed;left:50%;top:50%;translate:-50% -50%;width:calc(1920*var(--u));height:calc(1080*var(--u));display:grid;grid-template-columns:repeat(3,calc(536*var(--u)));grid-template-rows:calc(70*var(--u)) calc(886*var(--u)) calc(60*var(--u));justify-content:space-evenly;align-content:space-evenly;background:radial-gradient(60% 60% at 50% 50%,#1a2a6c,transparent)}
.page h2{align-self:center;text-align:center;font-size:calc(42*var(--u));font-weight:800;letter-spacing:-.02em}
.ctl{grid-column:1/4;display:flex;justify-content:center;gap:calc(12*var(--u))}.ctl button{padding:0 calc(26*var(--u));border-radius:calc(30*var(--u));border:calc(2*var(--u)) solid #35529f}.ctl button[aria-pressed=true]{background:#6a2fe0;border-color:#c9a8ff}.ctl span{align-self:center;color:var(--soft);margin-left:calc(20*var(--u))}
/* the panel: 426 x 704 in the dashboard. Every size is cqw, a share of the panel's width, so it scales as one piece */
.ph{position:relative;container-type:inline-size}
.case{position:absolute;inset:0;padding:1.3cqw;border-radius:12cqw;background:linear-gradient(150deg,#59b4ff,#2563ff 30%,#5b2be0 65%,#b06bff);box-shadow:0 0 calc(50*var(--u)) rgba(100,90,255,.6)}
.scn{height:100%;border-radius:10.8cqw;padding:2.4cqw 4.8cqw 3.6cqw;display:flex;flex-direction:column;gap:2.2cqw;background:linear-gradient(#16225a,#0a1036)}
.z{position:relative}
.bar{flex:none;height:8.4cqw;display:grid;grid-template-columns:1fr 26cqw 1fr;align-items:center;font-size:6.6cqw;font-weight:700;line-height:1}.bar i{height:6.8cqw;border-radius:4cqw;background:#04060f}.bar b{padding-left:2cqw}.bar span{display:flex;gap:1.6cqw;justify-content:flex-end}.bar svg{height:4.8cqw;fill:#fff}
.hd{flex:none;display:flex;justify-content:space-between;align-items:center}.op{width:46cqw;height:16cqw;padding:2.2cqw 3.6cqw;border-radius:4cqw;background:#fff}.hd div{text-align:right;font-size:6.6cqw;line-height:1.1;white-space:nowrap}.hd div b{display:block;font-size:8.6cqw;font-weight:800}
img{display:block;width:100%;height:100%;object-fit:contain}.tl{display:block;width:26cqw;height:15.4cqw;padding:1.3cqw;border-radius:3cqw;background:#fff;overflow:hidden}.tl.full{padding:0}.tl.full img{object-fit:cover}
svg.g{flex:none;width:7cqw;height:7cqw;fill:none;stroke:currentColor;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
.v{display:flex;align-items:center;gap:1.6cqw;font-weight:800;letter-spacing:-.03em;line-height:1}
.grow{flex:1;min-height:0}
.unit{font-size:6.6cqw;font-weight:600;color:var(--soft);letter-spacing:0}
/* one colour each for download, upload and ping; the icon beside it says the same without colour */
.dl{color:var(--dl)}.ul{color:var(--ul)}.pg{color:var(--pg)}
.key{display:flex;align-items:center;justify-content:flex-end;gap:1.4cqw;font-size:6.8cqw;font-weight:700;line-height:1}.key .pg{margin-left:4cqw}.key svg.g{width:7cqw;height:7cqw}.key em{font-style:normal;margin-right:auto}
/* A */
.a{display:grid;grid-template-rows:7.4cqw repeat(3,minmax(0,1fr))}.a>div:not(.nm){display:grid;align-content:center;gap:1cqw;border-top:.4cqw solid rgba(140,170,255,.25)}.a>.k{display:block!important;border:0!important}.a>.k+div{border-color:transparent!important}
.a>div:not(.nm,.k){grid-template:"w d s" auto "w e e" auto/24cqw auto minmax(0,1fr);column-gap:2.2cqw;row-gap:.4cqw;align-items:center}.a .tl{grid-area:w;width:24cqw;height:17.4cqw}.a .v.d{grid-area:d;font-size:17.6cqw;gap:1cqw}.a .v.d svg.g{width:8cqw;height:8cqw}.a .sp{grid-area:s;height:13cqw}.a .e{grid-area:e;display:flex;gap:7cqw}.a .e .v{font-size:11.2cqw}.a .e svg.g{width:8cqw;height:8cqw}
/* sparkline: recent download results, oldest at the left, the dot is the number shown */
.sp{position:relative;min-width:0}.sp svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.sp i{position:absolute;right:0;width:3.4cqw;height:3.4cqw;border-radius:50%;background:#fff;translate:50% -50%;box-shadow:0 0 2cqw #63daff}
.a .sp{margin-right:1.7cqw}
/* B */
.b{display:flex;flex-direction:column;justify-content:space-between}.big{display:grid;grid-template-columns:auto 1fr;align-items:center;column-gap:4cqw}.big .n{font-size:31cqw;font-weight:800;letter-spacing:-.05em;line-height:.84;padding:1cqw 0}.big .s{display:grid;gap:2cqw}.big .v{font-size:13cqw}.big svg.g{width:8.4cqw;height:8.4cqw}.big .key svg.g{width:7cqw;height:7cqw}.big .w{grid-column:1/3}
.b>.sp{height:10.4cqw;margin:0 1.7cqw 0 0}.tb>div{display:grid;grid-template-columns:27cqw 1.25fr 1fr 1fr;align-items:center;justify-items:end;height:15.2cqw;border-top:.4cqw solid rgba(140,170,255,.25);font-size:9.4cqw;font-weight:800;letter-spacing:-.03em}.tb svg.g{width:6cqw;height:6cqw;display:block}.tb>div:first-child{height:7.8cqw;border:0}.tb .tl{justify-self:start;width:21cqw;height:12.6cqw}.tb .d{font-size:12.6cqw}
/* C */
.c{display:flex;flex-direction:column;justify-content:space-between}.c .r{display:grid;grid-template-columns:repeat(3,1fr);gap:2.2cqw;text-align:center;line-height:1;font-weight:800;letter-spacing:-.04em}.c .r .tl{width:100%;height:17cqw}.c p{display:flex;align-items:center;gap:1.4cqw;font-size:6.6cqw;margin-bottom:.8cqw}.c p span{color:#fff}.c p svg.g{width:8cqw;height:8cqw}.c .g3{padding:1.6cqw 0 2.2cqw;border-radius:4cqw;background:rgba(110,150,255,.14)}.c .g3 p{padding-left:3cqw}.c .d .r{font-size:14.8cqw}.c .e .r{font-size:12cqw}.c .g3{padding:1.2cqw 0 1.6cqw}.c .r .tl{height:14.6cqw}.c .s3{display:grid;grid-template-columns:repeat(3,1fr);gap:7cqw;padding:2cqw 3.6cqw 1cqw 2.6cqw}.c .s3 .sp{height:8.4cqw}
/* apps and services */
.dock{flex:none;padding:1.8cqw 2.8cqw 2.4cqw;border-radius:5cqw;background:rgba(110,150,255,.18)}.dock p{display:flex;justify-content:space-between;font-size:6.6cqw;line-height:1.15;margin-bottom:1.2cqw;white-space:nowrap}.dock p b{font-weight:800}.dock .bad b{padding:0 2cqw;border-radius:3cqw;background:#d3233a}.dock ul{display:grid;grid-template-columns:repeat(8,1fr);gap:1.8cqw}.dock li{aspect-ratio:1;border-radius:22%;overflow:hidden;background:#fff}.dock svg{display:block;width:100%}.dock .pad{padding:.7cqw}.dock .no{opacity:.4}
.two{flex:none;display:grid;grid-template-columns:1fr 1fr;gap:2.2cqw}.two .dock{padding:1.6cqw 2.2cqw 2.2cqw}.two .dock ul{grid-template-columns:repeat(4,1fr);gap:1.4cqw}.two .dock p{letter-spacing:-.04em}.two .dock .bad b{padding:0 1cqw;margin-right:-.6cqw}
/* names of the parts */
.nm{display:none}.names .z>*:not(.nm){visibility:hidden}.names .z{border-radius:4cqw}.names .nm{display:grid;visibility:visible;position:absolute;inset:0;place-content:center;text-align:center;border-radius:3.4cqw;background:#21357f;font-size:6.6cqw;font-weight:700;line-height:1.15}.names .z.grow .nm{font-size:7.4cqw}
</style></head><body><main class="page" id="page"><h2>A. Three rows</h2><h2>B. One big number</h2><h2>C. Three columns</h2><article class="ph" id="A"></article><article class="ph" id="B"></article><article class="ph" id="C"></article><div class="ctl" id="ctl"></div></main>
<script>
{
/* ============ SAMPLE DATA: replace with the live sheet ============ */
@@JS@@
@@IC@@
const $=s=>document.querySelector(s),avg=(o,k)=>Math.round(o.speed.reduce((t,r)=>t+r[k],0)/3);let op=1,names=false;
const logo=t=>`<span class="tl${t==='Ookla'?' full':''}"><img src="${LOGO[t]}" alt="${t}"></span>`,nm=t=>`<div class="nm">${t}</div>`;
const clock=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Manila',hour:'2-digit',minute:'2-digit'});
const icons=a=>`<ul>${a.map(([n,k])=>`<li class="${k?'':'no'}${/TikTok|YouTube|VoLTE/.test(n)?' pad':''}">${n==='SMS'?SMS:`<img src="${LOGO[n]}" alt="${n}">`}</li>`).join('')}</ul>`;
/* last 8 download results per test; the newest is the number on the panel */
const HIST=8,past=(o,i)=>Array.from({length:HIST},(_,k)=>k===HIST-1?o.speed[i].down:Math.round(o.speed[i].down*(.78+.36*rnd(OPS.indexOf(o.name)*40+i*11+k+3))));
const spark=(v,t)=>{const lo=Math.min(...v),hi=Math.max(...v),y=n=>92-(n-lo)/(hi-lo||1)*84,p=v.map((n,k)=>`${(k/(v.length-1)*100).toFixed(1)},${y(n).toFixed(1)}`).join(' ');return`<div class="sp" role="img" aria-label="${t} download, last ${v.length} tests: ${v.join(', ')} Mbps"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><polygon points="0,100 ${p} 100,100" fill="#63daff" opacity=".16"/><polyline points="${p}" fill="none" stroke="#63daff" vector-effect="non-scaling-stroke" stroke-linejoin="round" stroke-linecap="round" style="stroke-width:1.1cqw"/></svg><i style="top:${y(v[v.length-1]).toFixed(1)}%"></i></div>`};
const KEY=t=>`<div class="key">${t?`<em>${t}</em>`:''}<span class="dl">${ICO.down}</span><span class="ul">${ICO.up}</span>Mbps<span class="pg">${ICO.ping}</span>ms</div>`;
const dock=(t,a)=>{const k=a.filter(x=>x[1]).length;return`<div class="dock z"><p class="${k<a.length?'bad':''}"><span>${t}</span><b>${k}/${a.length}${a.length>4?' OK':''}</b></p>${icons(a)}${nm(t)}</div>`};
const shell=(o,body,foot)=>`<div class="case"><div class="scn"><div class="bar z"><b class="clk">${clock.format(Date.now())}</b><i></i><span>${BARS}</span>${nm('Phone status bar')}</div><div class="hd z"><h3 class="op"><img src="${LOGO[o.name]}" alt="${o.name}"></h3><div><b>5G</b>${LOCS[0]}</div>${nm('Logo, network, location')}</div>${body}${foot}</div></div>`;
function draw(){const o=DATA[0].ops[op],S=o.speed;
 $('#A').innerHTML=shell(o,`<div class="a grow z"><div class="k">${KEY()}</div>${S.map((r,i)=>`<div>${logo(r.test)}<div class="v d dl">${ICO.down}${r.down}</div>${spark(past(o,i),r.test)}<div class="e"><div class="v ul">${ICO.up}${r.up}</div><div class="v pg">${ICO.ping}${r.ping}</div></div></div>`).join('')}${nm('Ookla<br>Opensignal<br>Fast.com<br><br>one row each:<br>download and sparkline,<br>upload and ping under it')}</div>`,dock('Apps, services',o.apps));
 $('#B').innerHTML=shell(o,`<div class="b grow z"><div class="big"><div class="w">${KEY('Average')}</div><div class="n dl">${avg(o,'down')}</div><div class="s"><div class="v ul">${ICO.up}${avg(o,'up')}</div><div class="v pg">${ICO.ping}${avg(o,'ping')}</div></div></div>${spark(past(o,0).map((_,k)=>Math.round([0,1,2].reduce((t,i)=>t+past(o,i)[k],0)/3)),'Average')}<div class="tb"><div><span></span><span class="dl">${ICO.down}</span><span class="ul">${ICO.up}</span><span class="pg">${ICO.ping}</span></div>${S.map(r=>`<div>${logo(r.test)}<span class="d dl">${r.down}</span><span class="ul">${r.up}</span><span class="pg">${r.ping}</span></div>`).join('')}</div>${nm('Average of the 3 tests,<br>download very large,<br>one wide sparkline<br><br>then a small table:<br>Ookla<br>Opensignal<br>Fast.com')}</div>`,dock('Apps, services',o.apps));
 $('#C').innerHTML=shell(o,`<div class="c grow z"><div class="r">${S.map(r=>logo(r.test)).join('')}</div>${[['down','dl','Mbps','d'],['up','ul','Mbps','e'],['ping','pg','ms','e']].map(([k,t,u,c])=>`<div class="g3 ${c} ${t}"><p>${ICO[k]}<span>${u}</span></p><div class="r">${S.map(r=>`<b>${r[k]}</b>`).join('')}</div>${k==='down'?`<div class="s3">${S.map((r,i)=>spark(past(o,i),r.test)).join('')}</div>`:''}</div>`).join('')}${nm('Ookla, Opensignal<br>and Fast.com<br>side by side<br><br>download with sparklines,<br>then upload, then ping')}</div>`,`<div class="two">${dock('Apps',o.apps.slice(0,4))}${dock('Services',o.apps.slice(4))}</div>`);
 $('#ctl').innerHTML=OPS.map((n,i)=>`<button data-o="${i}" aria-pressed="${i===op}">${n}</button>`).join('')+`<button data-n aria-pressed="${names}">Part names</button><span>Sample data</span>`;$('#page').classList.toggle('names',names)}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.o)op=+b.dataset.o;else names=!names;draw()});
draw();setInterval(()=>document.querySelectorAll('.clk').forEach(e=>e.textContent=clock.format(Date.now())),1000);
}
</script></body></html>'''
open('pan.html','w').write(html.replace('@@JS@@',js).replace('@@IC@@',ic))
