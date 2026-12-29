# map camera: cyc.html (dashboard with location cycle) -> fly.html
import re,json,base64
s=open('cyc.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
im=lambda n:'data:image/webp;base64,'+base64.b64encode(open(f'geo/{n}.webp','rb').read()).decode()
V=json.load(open('views.json'));K=['bgc','moa','mkt']
import math
X0,Y0=121.0150,14.5475;kx=111320*math.cos(math.radians(Y0))
CAM=[dict(x=round((V[k]['v']['at'][0]-X0)*kx),y=round((V[k]['v']['at'][1]-Y0)*111320),h=V[k]['v']['dir'],t=V[k]['v']['tilt'],d=V[k]['v']['dist']) for k in K]
SP=[[ [round((x-50)*8,1),round((y-50)*10.6,1)] for x,y in json.load(open(f'geo/{k}_w.pins.json'))['pins']] for k in K]
MK=[[ [n,round((x-50)*8,1),round((y-50)*10.6,1)] for n,x,y in json.load(open(f'geo/{k}_w.pins.json')).get('marks',[])] for k in K]
for k in K:
    s,n=re.subn(r'--i-'+k+r':url\([^)]*\);','',s);assert n==1,(k,n)
sub('<div id="map" class="mp"></div>','<div id="map" class="mp"><img class="plane" alt="" src="'+im('flat')+'">'+''.join(f'<div class="cl"><img alt="" src="{im(k+"_w")}"></div>' for k in K)+'<div class="n" role="img" aria-label="North"><svg viewBox="0 0 52 52"><g><path d="M26 6l7 13H19z" fill="#ff5d73"/></g><text x="26" y="34" text-anchor="middle" font-size="21" font-weight="800" fill="#fff" font-family="inherit">N</text></svg></div><div class="ft"></div></div>')
css='''
/* ---- map camera: a flat city for the flight, and one 3D close-up per area that lines up with it ---- */
.mp{background:#0a2f6b}.mp .plane,.mp .cl{position:absolute;left:calc(180*var(--u));top:calc(225*var(--u));will-change:transform;max-width:none}
.mp .plane{width:calc(3250*var(--u));height:calc(2350*var(--u));margin:calc(-1175*var(--u)) 0 0 calc(-1625*var(--u))}
.mp .cl{width:calc(800*var(--u));height:calc(1060*var(--u));margin:calc(-530*var(--u)) 0 0 calc(-400*var(--u))}.mp .cl>img{width:100%;height:100%}.mp .cl.off{visibility:hidden}
.mp .n{top:calc(400*var(--u));right:calc(18*var(--u));width:calc(48*var(--u));height:calc(48*var(--u));z-index:4}.mp .n g{transform-origin:26px 26px}.mp .cl .pt span{translate:calc(-50% + var(--dx,0px)) 0}
/* Amphitheater and Abensons have their names under the pin, clear of Main Stage */
.mp .cl .pt:is([data-l="1"],[data-l="2"]) span,.mp .cl .pt:is([data-l="1"],[data-l="2"])[aria-pressed=true] span{bottom:auto;top:calc(30*var(--u))}.mp .cl .pt[data-l="2"] span,.mp .cl .pt[data-l="2"][aria-pressed=true] span{top:calc(45*var(--u))}
/* MOA South has its name under the pin and Terrapark on the left of it, clear of the spots beside them */
.mp .cl .pt[data-l="4"] span,.mp .cl .pt[data-l="4"][aria-pressed=true] span{bottom:auto;top:calc(30*var(--u))}
.mp .cl .pt[data-l="8"] span,.mp .cl .pt[data-l="8"][aria-pressed=true] span{bottom:auto;top:calc(-26*var(--u));translate:calc(-50% - 118*var(--u)) 0}
.mp .cl .pt[data-l="7"] span,.mp .cl .pt[data-l="7"][aria-pressed=true] span{bottom:auto;top:calc(-12*var(--u));translate:calc(-100% - 32*var(--u)) 0}
/* landmarks: a name and a small diamond on the building, quieter than the test spots and not clickable */
.mp .cl .lm{position:absolute;width:0;height:0;pointer-events:none;z-index:1}
.mp .cl .lm::before{content:"";position:absolute;width:calc(13*var(--u));height:calc(13*var(--u));left:calc(-6.5*var(--u));top:calc(-6.5*var(--u));rotate:45deg;background:#fff;box-shadow:0 0 0 calc(3*var(--u)) rgba(5,8,23,.75)}
.mp .cl .lm span{position:absolute;left:0;bottom:calc(17*var(--u));translate:calc(-50% + var(--dx,0px)) 0;display:flex;align-items:center;gap:calc(7*var(--u));white-space:nowrap;font-size:calc(26*var(--u));font-weight:600;line-height:1;letter-spacing:-.01em;color:#fff;padding:calc(5*var(--u)) calc(10*var(--u)) calc(7*var(--u));border-radius:calc(8*var(--u));background:rgba(5,8,23,.8)}
.mp .cl .lm svg{width:calc(20*var(--u));height:calc(22*var(--u));flex:none}
/* the spot in focus sends out rings once the camera has landed */
.mp .cl .pt i{position:absolute;left:0;top:0;width:calc(42*var(--u));height:calc(42*var(--u));margin:calc(-21*var(--u)) 0 0 calc(-21*var(--u));border-radius:50%;border:calc(5*var(--u)) solid #ecdcff;background:rgba(160,77,255,.45);opacity:0;pointer-events:none}
.mp.land .pt[aria-pressed=true] i{animation:ring 2.4s cubic-bezier(.15,.6,.4,1) infinite}.mp.land .pt[aria-pressed=true] i+i{animation-delay:1.2s}
.mp.land .cl .pt[aria-pressed=true]::before{animation:beat 2.4s ease-in-out infinite}
@keyframes ring{0%{transform:scale(.9);opacity:.95}80%,100%{transform:scale(3.4);opacity:0}}@keyframes beat{0%,100%{scale:1}12%{scale:1.18}40%{scale:1}}
@media(prefers-reduced-motion:reduce){.mp.land .pt :is(i,i+i){animation:none!important}.mp.land .cl .pt[aria-pressed=true]::before{animation:none!important}}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
s,n=re.subn(r'NORTH=\[[^\]]*\]','NORTH=[0,0,0]',s);assert n==1
i=s.index('const mapPanel=l=>');j=s.index("`};\n",i)+4
s=s[:i]+'''/* CAM: where each area's close-up was taken from (metres from the centre of the flat city, heading, tilt, distance). SPOTS: its pins, from the centre of the picture */
const CAM='''+json.dumps(CAM)+''',SPOTS='''+json.dumps(SP)+''',MARKS='''+json.dumps(MK)+''',FOCAL=1252.8,WIDE=.45,FLY=4400,PAN=2400; /* FLY: between areas, PAN: between spots of one area, in milliseconds */
const mapEl=document.querySelector('#map'),plane=mapEl.querySelector('.plane'),close=[...mapEl.querySelectorAll('.cl')],needle=mapEl.querySelector('.n g');
close.forEach((c,a)=>{c.insertAdjacentHTML('beforeend',AREAS[a][1].map((l,i)=>spot(l,[(SPOTS[a][i][0]/8+50),(SPOTS[a][i][1]/10.6+50)],false).replace('<span>','<i></i><i></i><span>')).join('')+MARKS[a].map(([n,x,y])=>`<div class="lm" style="left:${x/8+50}%;top:${y/10.6+50}%"><span><svg viewBox="0 0 20 22" aria-hidden="true"><path fill="#9cc3ff" fill-rule="evenodd" d="M2 22V2h10v6h6v14h-6v-4H9v4zM5 5v2h1.500V5zM8 5v2h1.500V5zM5 9.500v2h1.500v-2zM8 9.500v2h1.500v-2zM5 14v2h1.500v-2zM8 14v2h1.500v-2zM14 11v2h1.500v-2zM14 15v2h1.500v-2z"/></svg>${n}</span></div>`).join(''))});
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,ease=t=>{t=clamp(t,0,1);return t<.5?4*t*t*t:1-(2-2*t)**3/2},soft=t=>{t=clamp(t,0,1);return t*t*(3-2*t)};
/* the resting view of a spot: as close as keeps every pin of the area in sight, with the current one as near the middle as that allows */
const rest=l=>{const a=areaOf(l),P=[...SPOTS[a],...MARKS[a].map(m=>[m[1],m[2]+24])],i=AREAS[a][1].indexOf(l),c=q=>P.map(p=>p[q]),lo=[Math.min(...c(0)),Math.min(...c(1))],hi=[Math.max(...c(0)),Math.max(...c(1))],low=[126,92,145][a],k=Math.min(1.35,280/(hi[0]-lo[0]||1),(low+125)/(hi[1]-lo[1]||1)); /* low: how far down a pin may stand; MOA South needs room for its name */
 return{k,x:clamp(-P[i][0]*k,-138-lo[0]*k,138-hi[0]*k),y:clamp(-P[i][1]*k,-125-lo[1]*k,low-hi[1]*k)}};
const U=n=>`calc(${n.toFixed(2)}*var(--u))`,near=v=>`translate(${U(v.x)},${U(v.y)}) scale(${v.k.toFixed(4)})`;
const ground=(v,c)=>`translate(${U(v.x)},${U(v.y)}) perspective(${U(FOCAL*v.k)}) rotateX(${(90-c.t).toFixed(2)}deg) rotateZ(${(-c.h).toFixed(2)}deg) scale(${(FOCAL*v.k/c.d*4).toFixed(4)}) translate(${U(-c.x/4)},${U(c.y/4)})`;
let shown=-1,flight=[],landing=0;
const still=l=>{const a=areaOf(l),v=rest(l);plane.style.transform=ground(v,CAM[a]);close.forEach((c,i)=>{c.classList.toggle('off',i!==a);c.style.opacity='';if(i===a){c.style.transform=near(v);c.querySelectorAll('.pt,.lm').forEach(p=>p.style.transform=`scale(${1/v.k})`)}});needle.style.transform=`rotate(${NORTH[a]}deg)`};
/* keep every name inside the panel */
const names=l=>{const a=areaOf(l),v=rest(l),u=mapEl.clientWidth/356;const P=[...SPOTS[a],...MARKS[a].map(m=>[m[1],m[2]])];close[a].querySelectorAll('.pt,.lm').forEach((p,i)=>{const w=p.querySelector('span').offsetWidth/u/2+8,x=178+P[i][0]*v.k+v.x;p.style.setProperty('--dx',U(clamp(x,w,356-w)-x))})};
function showMap(l){const from=shown,a=areaOf(l),v=rest(l);if(from===l)return;shown=l;flight.forEach(f=>f.cancel());flight=[];clearTimeout(landing);
 mapEl.querySelector('.ft').innerHTML=`<span class="ar">${AREAS[a][0]}</span><b class="sp1">${LOCS[l]}</b>${overview(a)}<div class="cr" style="position:static;margin-top:.5em">${CREDIT}</div>`;
 mapEl.querySelectorAll('.cl .pt').forEach(p=>p.setAttribute('aria-pressed',+p.dataset.l===l));still(l);names(l);
 if(from<0||matchMedia('(prefers-reduced-motion:reduce)').matches){mapEl.classList.add('land');return}
 mapEl.classList.remove('land');
 const b=areaOf(from),v0=rest(from),far=a!==b,N=far?60:30,time=far?FLY:PAN,A=CAM[b],B=CAM[a],steps=Array.from({length:N+1},(_,i)=>i/N),hop=Math.hypot(B.x-A.x,B.y-A.y),turnBy=((B.h-A.h+540)%360)-180,top=Math.log(Math.max(hop*.8,1.7*Math.max(A.d,B.d))/Math.sqrt(A.d*B.d));
 const lens=t=>{if(!far){const e=ease(t);return{k:Math.exp(mix(Math.log(v0.k),Math.log(v.k),e))*(1-.32*Math.sin(Math.PI*soft(t))**2),x:mix(v0.x,v.x,e),y:mix(v0.y,v.y,e)}}
  const q=t<.5?ease(t/.32):1-ease((t-.68)/.32),w=t<.5?v0:v;return{k:Math.exp(mix(Math.log(w.k),Math.log(WIDE),q)),x:w.x*(1-q),y:w.y*(1-q)}};
 const cam=t=>{const e=far?ease((t-.12)/.76):1,r=Math.sin(Math.PI*e);return far?{x:mix(A.x,B.x,e),y:mix(A.y,B.y,e),h:A.h+turnBy*e,t:mix(A.t,B.t,e)+26*r,d:Math.exp(mix(Math.log(A.d),Math.log(B.d),e)+top*r*r)}:B};
 const run=(el,f)=>{const m=el.animate(steps.map(f),{duration:time,easing:'linear'});flight.push(m);return m};
 const view=steps.map(lens);run(plane,(t,i)=>({transform:ground(view[i],cam(t))}));
 const go=(c,fade)=>{run(c,(t,i)=>({transform:near(view[i]),opacity:fade(t),visibility:'inherit'}));c.querySelectorAll('.pt,.lm').forEach(p=>run(p,(t,i)=>({transform:`scale(${(1/view[i].k).toFixed(4)})`})))};
 if(far){go(close[b],t=>1-soft((t-.12)/.12));go(close[a],t=>soft((t-.77)/.12))}else go(close[a],()=>1);
 const n0=NORTH[b],n1=NORTH[a],dn=((n1-n0+540)%360)-180;run(needle,t=>({transform:`rotate(${n0+dn*(far?ease((t-.12)/.76):1)}deg)`}));
 flight[0].onfinish=()=>mapEl.classList.add('land')}
addEventListener('resize',()=>setTimeout(()=>names(shown),300));document.fonts.ready.then(()=>{if(shown>=0)names(shown)});
'''+s[j:]
sub("$('#map').innerHTML=mapPanel(loc)","showMap(loc)")
i=s.index("for(const q of moved");j=s.index("};\n",i);s=s[:i]+"$('#charts').animate([{opacity:.15},{opacity:1}],{duration:700,easing:'ease-out'})"+s[j:]
sub("const moved=areaOf(l)!==areaOf(loc);loc=l","loc=l")
s=s.replace("let shown=-1,flight=[],landing=0;","let shown=-1,flight=[];").replace("clearTimeout(landing);","")
open('fly.html','w').write(s);print(len(s))
