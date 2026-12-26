# last build step: side phones show all speeds and one status. Run after build_layout.py
s=open('layout.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
css='''
/* ---- side phones: download, upload and ping per test, one apps and services status ---- */
.mini{display:none}
.ph:not([data-at="0"]) :is(.hd,.a,.two){display:none!important}
.ph:not([data-at="0"]) .mini{display:flex;flex-direction:column;flex:1;min-height:0;gap:2.3cqw;padding-bottom:4.6cqw}
.mini .mo{flex:none;height:21cqw;padding:2.4cqw 6cqw 0;display:flex;justify-content:center}.mini .mo img{width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 .7cqw 1.4cqw rgba(0,0,0,.45))}
.mini .rows{flex:1;min-height:0;display:grid;grid-template-rows:repeat(3,minmax(0,1fr))}
.mini .r{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;border-top:.5cqw solid rgba(255,255,255,.24)}.mini .r:first-child{border:0}
.mini .tl{display:grid;grid-template:minmax(0,1fr)/minmax(0,1fr);background:#fff;overflow:hidden;width:35cqw;height:28cqw;padding:2cqw;border-radius:5cqw}.mini .tl.full{padding:0}.mini .tl img{width:100%;height:100%;object-fit:contain}.mini .tl.full img{object-fit:cover}
.mini .n{color:var(--dl);font-weight:900;font-size:23cqw;line-height:1;letter-spacing:-.045em;text-align:right}
.mini .q{display:flex;justify-content:space-between;font-size:10.4cqw;font-weight:500;line-height:1;letter-spacing:-.02em}.mini .q span{display:flex;align-items:center;gap:1.2cqw}.mini svg.g{width:8.6cqw;height:8.6cqw;flex:none}
.mini .ss{flex:none;height:21.6cqw;display:grid;grid-template-columns:1fr 1fr;gap:2.6cqw;margin:0 -1.2cqw}
.mini .s2{border-radius:5.5cqw;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.5cqw;background:#2fdc8b;color:#04231a;font-weight:900;font-size:10.6cqw;line-height:1;letter-spacing:-.02em;white-space:nowrap}.mini .s2 p{margin:0;display:flex;align-items:center;gap:2.2cqw}
.mini .s2 svg.fc{width:8.6cqw;height:8.6cqw;fill:none;stroke:currentColor;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}.mini .s2.bad{background:#d3233a;color:#fff;box-shadow:0 0 0 .8cqw #fff}.mini .s2.bad{gap:.9cqw}.mini .s2.bad p{font-size:11.4cqw}.mini .s2.bad svg.fc{width:9.6cqw;height:9.6cqw}
.mini .s2 div{display:flex;gap:1cqw}.mini .s2 span{width:9.4cqw;height:9.4cqw;border-radius:2.3cqw;overflow:hidden;background:#fff;display:block}.mini .s2.many span{width:9cqw;height:9cqw;border-radius:2.2cqw}.mini .s2 span.pad{padding:.8cqw}.mini .s2 span :is(img,svg){width:100%;height:100%;object-fit:contain;display:block}
.mini.c .tl{width:28cqw;height:24cqw}.mini.c .r{column-gap:3cqw}.mini.c .n{font-size:20cqw;margin-bottom:.4cqw;display:flex;align-items:center;gap:2.4cqw}
.mini .n,.mini .q span{align-items:baseline!important}.mini .r{padding-bottom:.8cqw}.mini .q span{gap:1.8cqw!important}
'''
i=s.index('</style>',s.index('/* phone at the side'));s=s[:i]+css+s[i:]
sub('<i class="home"></i></div></div>`;','${mini(o)}<i class="home"></i></div></div>`;')
js='''/* phone at the side: all speeds per test, then apps and services apart. A tile counts what failed: 1/4, a sad face and the failed logos */
const TICK='<svg class="fc" viewBox="0 0 48 48" aria-hidden="true"><path style="stroke-width:7.500" d="M8 26l11 11L40 12"/></svg>';
const half=(name,a)=>{const bad=a.filter(x=>!x[1]),k=bad.length;return`<div class="s2${k?' bad':''}${k>3?' many':''}" role="group" aria-label="${name}: ${k?`${k} of ${a.length} failed, ${bad.map(x=>x[0]).join(', ')}`:'all OK'}">${k?`<p>${k}/${a.length}${SAD}</p><div>${bad.map(([t])=>`<span${/TikTok|YouTube|VoLTE/.test(t)?' class="pad"':''}>${t==='SMS'?SMS:`<img src="${LOGO[t]}" alt="${t}">`}</span>`).join('')}</div>`:`${TICK}<p>ALL OK</p>`}</div>`};
const strip=o=>`<div class="ss">${half('Apps',o.apps.slice(0,4))}${half('Services',o.apps.slice(4))}</div>`;
const mini=o=>`<div class="mini c"><div class="mo"><img src="${LOGO[o.name]}" alt="${o.name}"></div><div class="rows">${o.speed.map(x=>`<div class="r">${logo(x.test)}<div><div class="n">${VT('DL')}${x.down}</div><div class="q"><span class="ul">${VT('UL')}${x.up}</span><span class="pg">${VT('RTT')}${x.ping}</span></div></div></div>`).join('')}</div>${strip(o)}</div>`;
'''
sub('/* one operator, one phone */',js+'/* one operator, one phone */')
sub('''$('#unit').innerHTML=`<span class="dl" style="display:flex">${ICO.down}</span>Mbps`;''','''$('#unit').innerHTML='Mbps<span class="pg" style="margin-left:.6em">ms</span>';''')
open('layout.html','w').write(s);print(len(s))
