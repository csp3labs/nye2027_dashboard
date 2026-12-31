# in.html -> out.html: the sites pop up on the map when the camera has landed on a test point. Runs after mkplace.py, needs sites.json (metres from the centre of the flat city, made from the deployment pictures)
import re,sys,json,hashlib
s=open(sys.argv[1]).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
RED,EX,EZ,RR,DK='#ff5a6e','#ffffff','#2fd2ff','#ffa63d','#050817'
def line(d,c,w,x=''):return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{d}" stroke="{DK}" stroke-width="{w+5}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/></g>{x}'
# type: name, width, height, where the place itself is inside the drawing, drawing
ART={'cow':('COW',40,52,20,30,line('M20 12V47M6 12H34M6 5V19M13 7V17M27 7V17M34 5V19',RED,4.6)),
'sc':('SCAFF',44,34,22,17,line('M7 5H37M4 18H40M15 5L8 30M29 5L36 30',RED,4.8)),
'ex':('Macro',36,42,18,37,line('M18 15L10 38H26L18 15M13 29H23M11 8Q8.5 13 11 18M25 8Q27.5 13 25 18M6 5Q1.5 13 6 21M30 5Q34.5 13 30 21',EX,2.8,f'<circle cx="18" cy="13" r="3.6" fill="{EX}"/>')),
'ez':('Easy Macro',22,22,11,11,f'<circle cx="11" cy="11" r="8" fill="{EZ}" stroke="{DK}" stroke-width="3"/>'),
'rru':('Book RRU',22,22,11,11,f'<rect x="5" y="3" width="12" height="16" rx="2.5" fill="{RR}" stroke="{DK}" stroke-width="2.6"/>')}
S=json.load(open('sites.json'))
i=s.rindex('</style>');s=s[:i]+'''
/* ---- sites on the map: they pop up around the test point once the camera has landed, and leave before it moves on ---- */
.mp .site{position:absolute;width:0;height:0;pointer-events:none;z-index:0}.mp .cl .site{z-index:2}.mp .cl .pt{z-index:1}.mp .cl .pt[aria-pressed=true]{z-index:3}.mp .cl .lm{z-index:1}
.mp.land .cl .pt:not([aria-pressed=true])::before{scale:.62;opacity:.85}.mp .cl .pt::before{transition:scale .3s,opacity .3s}
.mp .site svg{position:absolute;overflow:visible;transform:scale(0);transition:transform .18s ease-in;width:calc(var(--w)*var(--z,1)*var(--u));height:calc(var(--h)*var(--z,1)*var(--u));left:calc(var(--x)*var(--z,1)*-1*var(--u));top:calc(var(--y)*var(--z,1)*-1*var(--u))}
.mp.land .site svg{transform:none;transition:transform .45s cubic-bezier(.3,1.7,.5,1) var(--d)}
/* names while the camera moves, sites once it stands; the name of the test point stays in large letters below the map */
.mp .cl :is(.pt,.lm) span{transition:opacity .4s}.mp.land .cl :is(.pt,.lm) span{opacity:0}
.mp .sk{position:absolute;left:calc(10*var(--u));right:calc(10*var(--u));top:calc(10*var(--u));z-index:3;display:flex;flex-wrap:wrap;gap:calc(4*var(--u)) calc(13*var(--u));padding:calc(7*var(--u)) calc(11*var(--u)) calc(8*var(--u));border-radius:calc(12*var(--u));background:rgba(5,8,23,.8);font-size:calc(20*var(--u));font-weight:600;line-height:1.15;color:#fff;pointer-events:none;opacity:0;transition:opacity .3s}
.mp.land .sk{opacity:1}.mp .sk span{display:inline-flex;align-items:center;gap:calc(6*var(--u));white-space:nowrap}.mp .sk svg{height:calc(20*var(--u));width:auto}
.mp .sk.lo{top:calc(380*var(--u));right:auto;padding-block:calc(5*var(--u)) calc(6*var(--u))}
.mob .mp .sk{font-size:calc(15*var(--u));right:auto}.mob .mp .sk svg{height:calc(15*var(--u))}
@media(prefers-reduced-motion:reduce){.mp .site svg,.mp.land .site svg{transition:none}}
'''+s[i:]
sub('<div class="rn" aria-hidden="true"></div><div class="ft"></div>','<div class="rn" aria-hidden="true"></div><div class="sk"></div><div class="ft"></div>')
sub('let shown=-1,flight=[];','''/* SITES: per area and type, metres from the centre of the flat city. SITE: name, size and drawing of each type, and its scale on the map */
const SITES='''+json.dumps(S,separators=(',',':'))+''',SITE='''+json.dumps({k:dict(n=v[0],w=v[1],h=v[2],x=v[3],y=v[4],a=v[5],z={'cow':.86,'sc':.86,'ex':.72,'ez':.85,'rru':.85}[k]) for k,v in ART.items()},separators=(',',':'))+''';
const siteArt=t=>`<svg viewBox="0 0 ${SITE[t].w} ${SITE[t].h}" aria-hidden="true">${SITE[t].a}</svg>`,SITEAT=SITES.map((q,a)=>['ex','ez','rru','sc','cow'].flatMap(t=>(q[t]||[]).map(p=>[t,...seen(CAM[a],p)])));
/* an icon that would lie under a pin steps aside, just clear of it: at this scale the two places are the same spot */
const CLEAR={cow:48,sc:40,ex:32,ez:33,rru:33};
SITEAT.forEach((L,a)=>{const k=Math.min(...AREAS[a][1].map(l=>rest(l).k)),done=[];L.reverse().forEach(q=>{const c=CLEAR[q[0]]/k,up=q[0]==='cow'?0:q[0]==='ex'?12/k:0;
 for(let n=0;n<6;n++){let hit=false;for(const[X,Y,r]of[...SPOTS[a].map(p=>[...p,c]),...done.map(p=>[p[1],p[2],(q[0]==='rru'||q[0]==='ez'?(p[0]==='rru'||p[0]==='ez'?15:23):30)/k])]){let dx=q[1]-X,dy=q[2]-up-Y,d=Math.hypot(dx,dy);if(d<r-.5){if(d<1){dx=1;dy=0;d=1}q[1]=X+dx/d*r;q[2]=Y+dy/d*r+up;hit=true}}if(!hit)break}done.push(q)});L.reverse()});
close.forEach((c,a)=>c.querySelector('.rg').insertAdjacentHTML('afterend',SITEAT[a].map(([t,x,y])=>`<div class="site" style="left:${x/8+50}%;top:${y/10.6+50}%;--w:${SITE[t].w};--h:${SITE[t].h};--x:${SITE[t].x};--y:${SITE[t].y};--z:${SITE[t].z}">${siteArt(t)}</div>`).join('')));
/* nearest to the test point first */
const siteTurn=l=>{const a=areaOf(l),v=rest(l),i=AREAS[a][1].indexOf(l),[X,Y]=SPOTS[a][i]||[0,0],D=SITEAT[a].map(q=>Math.hypot(q[1]-X,q[2]-Y)),R=[...D].sort((p,q)=>p-q);close[a].querySelectorAll('.site').forEach((e,k)=>e.style.setProperty('--d',(200+R.indexOf(D[k])*Math.min(90,1800/D.length)).toFixed()+'ms'));
 mapEl.querySelector('.sk').className=a?'sk lo':'sk';mapEl.querySelector('.sk').innerHTML=['cow','sc','ex','ez','rru'].filter(t=>SITEAT[a].some(q=>{const x=180+v.x+q[1]*v.k,y=225+v.y+q[2]*v.k;return q[0]===t&&x>6&&x<350&&y>(a?10:78)&&y<425})).map(t=>`<span>${siteArt(t)}${SITE[t].n}</span>`).join('')};
let shown=-1,flight=[];''')
sub("c.querySelectorAll('.pt,.lm').forEach(p=>p.style.transform=`scale(${1/v.k})`)","c.querySelectorAll('.pt,.lm,.site').forEach(p=>p.style.transform=`scale(${1/v.k})`)")
sub(" mapWords(l);still(l);names(l);\n"," siteTurn(l);mapWords(l);still(l);names(l);\n")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open(sys.argv[2],'w').write(s);print(len(s))
