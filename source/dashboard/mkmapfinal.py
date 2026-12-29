# final map panel (version A): real places, on top of layout.html -> final.html, and the same places in panel.html -> panelf.html
import base64,json,re,io
from PIL import Image
s=open('layout.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def img(n,q=80):
    f=io.BytesIO();Image.open(f'geo/{n}.png').convert('RGB').save(f,'WEBP',quality=q);return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
pins=lambda n:json.load(open(f'geo/{n}.pins.json'))
K=['bgc','moa','mkt'];N=['bgc','moa','mkt','all']
def places():
    global s
    sub('<span>${PIN}${LOCS[loc]}</span>','<span${LOCS[loc].length>12?\' style="font-size:.86em"\':\'\'}>${PIN}${LOCS[loc]}</span>')
    s=re.sub(r"const LOCS=\[.*?\],OPS=","const AREAS=[['BGC',[0,1,2,7]],['MOA',[3,4,8]],['Makati',[5,6]]],LOCS=['Main Stage','Amphitheater','Abensons','MOA North','MOA South','Makati Ave','Paseo de Roxas','Terrapark','MOA Stage'],ORDER=AREAS.flatMap(a=>a[1]),areaOf=l=>AREAS.findIndex(a=>a[1].includes(l)),OPS=",s,count=1)
    sub("'2026-12-23T15:45:00+08:00']","'2026-12-23T15:45:00+08:00','2026-12-23T15:05:00+08:00','2026-12-23T14:20:00+08:00','2026-12-23T13:40:00+08:00','2026-12-23T13:05:00+08:00']")
    sub("['5G',-92,10,380]]]","['5G',-92,10,380]],[['5G',-87,15,229],['4G',-98,5,41],['5G',-94,8,383]],[['5G',-91,11,231],['5G',-85,17,44],['4G',-106,1,386]],[['5G',-89,13,216],['5G',-87,15,29],['5G',-95,7,374]],[['5G',-86,16,227],['5G',-84,18,40],['5G',-93,9,381]]]")
places()
sub('Tests at Main stage are done.','Tests at Main Stage are done.');sub('Moving to North gate next.','Moving to MOA North next.');sub('Crowd is growing near Food street.','Crowd is growing at Makati Ave.')
i=s.index("$('#pic').innerHTML=PINS");j=s.index(".join('')",i)+9
print(s[j:j+60]);s=s[:i]+"$('#map').innerHTML=mapPanel(loc)"+s[j:]
sub("$('#loc').textContent=$('#now').textContent=LOCS[loc]","$('#now').textContent=LOCS[loc]")
sub('<div class="pic" id="pic"></div><div class="cap"><span>Test location</span><b id="loc"></b></div>','<div id="map" class="mp"></div>')
s=re.sub(r"const PINS=\[.*?\]\];",lambda m:'',s,count=1)
css='.screen{'+''.join(f'--i-{n}:url({img(n)});' for n in N)+'}'+'''
/* ---- map panel ---- */
.mp{position:absolute;inset:0;overflow:hidden;border-radius:inherit}
.mp button{font-family:inherit;color:#fff;cursor:pointer;border:0;padding:0;background:none}
.mp .pc{position:absolute;inset:0;background-size:cover;background-position:50% 0}
.mp .pt{position:absolute;width:0;height:0}.mp .pt::before{content:"";position:absolute;left:0;top:0;translate:-50% -50%;box-sizing:border-box;width:calc(26*var(--u));height:calc(26*var(--u));border-radius:50%;background:#fff;border:calc(5*var(--u)) solid var(--blue);box-shadow:0 0 0 calc(3*var(--u)) rgba(5,8,23,.7)}
.mp .pt[aria-pressed=true]{z-index:3}.mp .pt[aria-pressed=true]::before{width:calc(42*var(--u));height:calc(42*var(--u));border:calc(9*var(--u)) solid #a04dff;box-shadow:0 0 0 calc(4*var(--u)) #fff,0 0 calc(34*var(--u)) calc(14*var(--u)) #a04dff}
.mp .pt span{position:absolute;bottom:calc(26*var(--u));left:0;translate:var(--tx,-50%) 0;white-space:nowrap;font-size:calc(28*var(--u));font-weight:700;line-height:1;letter-spacing:-.01em;padding:calc(8*var(--u)) calc(14*var(--u)) calc(10*var(--u));border-radius:calc(14*var(--u));background:#0b1440;box-shadow:inset 0 0 0 calc(2*var(--u)) #4f83f5}
.mp .pt[aria-pressed=true] span{bottom:calc(36*var(--u));background:#6b35e0;box-shadow:inset 0 0 0 calc(2*var(--u)) #d9c4ff}
.mp .ft{position:absolute;inset:auto 0 0;padding:calc(46*var(--u)) calc(20*var(--u)) calc(16*var(--u));background:linear-gradient(transparent,#080e27 28%);pointer-events:none}.mp .ft button{pointer-events:auto}
.mp .ar{display:block;font-size:calc(30*var(--u));line-height:1.1;color:var(--soft)}.mp .sp1{display:block;font-size:calc(44*var(--u));font-weight:800;letter-spacing:-.03em;line-height:1.12;white-space:nowrap}
.mp .ov{position:relative;overflow:hidden;border-radius:calc(16*var(--u))}.mp .ov .in{position:absolute;left:0;right:0;top:50%;translate:0 -50%;aspect-ratio:720/560;background:var(--i-all) 50% 50%/100% 100%}
.mp .ov .pt[aria-pressed=true]::before{width:calc(34*var(--u));height:calc(34*var(--u));border-width:calc(7*var(--u));box-shadow:0 0 0 calc(3*var(--u)) #fff,0 0 calc(24*var(--u)) calc(8*var(--u)) #a04dff}
.mp .ov .pt span,.mp .ov .pt[aria-pressed=true] span{font-size:calc(28*var(--u));padding:calc(4*var(--u)) calc(11*var(--u)) calc(6*var(--u));bottom:auto;top:0;left:calc(26*var(--u));translate:0 -50%}
.mp .ov .pt:nth-child(3) span{left:auto!important;right:calc(26*var(--u))}.mp .ov .pt:nth-child(1) span{left:0!important;top:calc(28*var(--u))!important;translate:-62% 0!important}.mp .ft .ov{height:calc(147*var(--u));margin-top:calc(12*var(--u));box-shadow:0 0 0 calc(2*var(--u)) #3558c4}
.mp .cr{position:absolute;font-size:calc(14*var(--u));line-height:1;color:#c3d0f5;opacity:.85;white-space:nowrap}
.mp .n{position:absolute;right:calc(16*var(--u));top:calc(16*var(--u));width:calc(52*var(--u));height:calc(52*var(--u));border-radius:50%;background:rgba(8,14,39,.85);box-shadow:inset 0 0 0 calc(2*var(--u)) #4f83f5}.mp .n svg{width:100%;height:100%}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
js='''/* ---- map panel: A close-up of the current area, B whole map with a list, C one map per area ---- */
const PT='''+json.dumps({n:pins(n)['pins'] for n in N},separators=(',',':'))+''',NORTH='''+json.dumps([pins(n)['north'] for n in K])+''',KEYS=['bgc','moa','mkt'],CREDIT='© OpenStreetMap, Overture Maps';
const spot=(l,[x,y],on,name)=>`<button class="pt" data-l="${l}" aria-label="${name||LOCS[l]}" aria-pressed="${on}" style="left:${x}%;top:${y}%;--tx:${x<15?'-14%':x<34?'-28%':x>85?'-84%':x>66?'-72%':'-50%'}">${name===''?'':`<span>${name||LOCS[l]}</span>`}</button>`;
const overview=a=>`<div class="ov"><div class="in">${AREAS.map(([n,ls],i)=>spot(ls[0],PT.all[i],i===a,n)).join('')}</div></div>`;
const mapPanel=l=>{const a=areaOf(l),key=KEYS[a],[an,ls]=AREAS[a];return`<div class="pc" style="background-image:var(--i-${key})">${ls.map((x,i)=>spot(x,PT[key][i],x===l)).join('')}</div><div class="n" role="img" aria-label="North"><svg viewBox="0 0 52 52"><g transform="rotate(${NORTH[a]} 26 26)"><path d="M26 6l7 13H19z" fill="#ff5d73"/></g><text x="26" y="34" text-anchor="middle" font-size="21" font-weight="800" fill="#fff" font-family="inherit">N</text></svg></div><div class="ft"><span class="ar">${an}</span><b class="sp1">${LOCS[l]}</b>${overview(a)}<div class="cr" style="position:static;margin-top:.5em">${CREDIT}</div></div>`};
'''
sub('/* one operator, one phone */',js+'/* one operator, one phone */')
# the old stand-in city picture is no longer used here
s=re.sub(r'\.screen\{--m:url\([^)]*\)\}','',s)
for x in('--m:','id="opt"','MAPV','.mp.B','id="all"'):assert x not in s,x
open('final.html','w').write(s);print(len(s))
s=open('panel.html').read();places();open('panelf.html','w').write(s)
