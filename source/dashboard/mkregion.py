# event regions on the map: front.html -> region.html. Runs after mkfront.py.
# regions.json: the event regions, traced from pictures. Shaded regions only, no equipment positions
import json,math
s=open('front.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
X0,Y0=121.0150,14.5475;kx=111320*math.cos(math.radians(Y0))
D=json.load(open('regions.json'))
# the pictures show Region 3 and MOA in violet, but violet is the color of the main roads and the current pin on this map: orange instead
AR=[[('BGC REGION 1','Region 1','#ffe14d'),('BGC REGION 2','Region 2','#4fe08a'),('BGC REGION 3','Region 3','#ff9d5c')],[('MOA','MOA','#ff9d5c')],[('MAKATI','Makati','#4fe08a')]]
at=lambda k:dict(at=[round((D[k][0]-X0)*kx),round((D[k][1]-Y0)*111320)]) if k in D else {}
REG=[[dict(**at('at '+k),n=n,c=c,o=.28 if k=='MAKATI' else .62,p=[[[round((x-X0)*kx),round((y-Y0)*111320)] for x,y in q] for q in D[k]]) for k,n,c in a] for a in AR]
i=s.index('<img class="plane"');j=s.index('>',i)+1
s=s[:i]+'<div class="plane">'+s[i:j].replace('class="plane" ','')+'<svg class="rg" viewBox="-6500 -4700 13000 9400" aria-hidden="true"></svg></div>'+s[j:]
sub('<div class="ft"></div></div>','<div class="rn" aria-hidden="true"></div><div class="ft"></div></div>')
css='''
/* ---- event regions: hatched areas on the flat city and on the close-ups, with their names while the camera looks at the whole area ---- */
.mp .plane>img{display:block;width:100%;height:100%}.mp .rg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.mp .rn{position:absolute;left:calc(180*var(--u));top:calc(225*var(--u));z-index:3;pointer-events:none;opacity:0}
.mp .rn b{position:absolute;translate:-50% -50%;white-space:nowrap;font-size:calc(29*var(--u));line-height:1;font-weight:700;letter-spacing:-.01em;color:#0a0f26;background:var(--c);padding:calc(6*var(--u)) calc(12*var(--u)) calc(8*var(--u));border-radius:calc(9*var(--u));box-shadow:0 0 0 calc(3*var(--u)) rgba(5,8,23,.75)}
.mp .ar .rk{display:inline-block;width:.62em;height:.62em;border-radius:.16em;margin:0 .32em 0 .5em;background:var(--c)}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
sub("let shown=-1,flight=[];","""/* REG: the event regions of each area, in metres from the centre of the flat city. LOOK: how long the camera stays above the whole area, 0 leaves that stop out */
const REG="""+json.dumps(REG,separators=(',',':'))+""",LOOK=3000,OUT=2700,IN=2300;
const hatch=(id,c,w,o,f)=>`<pattern id="${id}" width="${w}" height="${w}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="${w}" height="${w}" fill="${c}" fill-opacity="${f}"/><rect width="${w*.2}" height="${w}" fill="${c}" fill-opacity="${o}"/></pattern>`;
const draw2=(rs,id,to,w,line,o)=>`<defs>${rs.map((r,i)=>hatch(id+i,r.c,w,o,r.o)).join('')}</defs>`+rs.map((r,i)=>`<path d="${r.p.map(q=>'M'+q.map(p=>to(p).map(v=>v.toFixed(1)).join()).join('L')+'Z').join('')}" fill="url(#${id+i})" stroke="${r.c}" stroke-width="${line}" stroke-linejoin="round" fill-rule="evenodd"/>`).join('');
/* a place on the ground, seen by the camera of a close-up, from the centre of its picture */
const seen=(c,p)=>{const t=c.t*Math.PI/180,e=p[0]-c.x,n=p[1]-c.y,z=FOCAL/(c.d+n*Math.cos(t));return[e*z,-n*Math.sin(t)*z]};
mapEl.querySelector('.plane .rg').innerHTML=REG.map((rs,a)=>draw2(rs,'hp'+a+'_',p=>[p[0],-p[1]],26,[7,9,6][a],.85)).join('');
close.forEach((c,a)=>c.querySelector('img').insertAdjacentHTML('afterend',`<svg class="rg" viewBox="-400 -530 800 1060" aria-hidden="true">${draw2(REG[a],'hc'+a+'_',p=>seen(CAM[a],p),15,3.5,.6)}</svg>`));
/* the camera above a whole area: straight down, as near as shows all its regions */
const LOOKAT=REG.map(rs=>{const P=rs.flatMap(r=>r.p.flat()),c=q=>P.map(p=>p[q]),x=[Math.min(...c(0)),Math.max(...c(0))],y=[Math.min(...c(1)),Math.max(...c(1))],d=Math.max((x[1]-x[0])/300,(y[1]-y[0])/320)*FOCAL*WIDE;return{x:(x[0]+x[1])/2,y:(y[0]+y[1])/2,h:0,t:90,d}});
const regionNames=a=>REG[a].map(r=>{const q=r.p[0],L=LOOKAT[a],z=FOCAL*WIDE/L.d;let A=0,X=0,Y=0;q.forEach((p,i)=>{const n=q[(i+1)%q.length],f=(p[0]-L.x)*(n[1]-L.y)-(n[0]-L.x)*(p[1]-L.y);A+=f;X+=(p[0]+n[0]-2*L.x)*f;Y+=(p[1]+n[1]-2*L.y)*f});const[l,t]=r.at?[(r.at[0]-L.x)*z,(L.y-r.at[1])*z]:[X/3/A*z,-Y/3/A*z];return`<b style="--c:${r.c};left:${U(l)};top:${U(t)}">${r.n}</b>`}).join('');
/* the region a test point stands in, only for areas with more than one */
const inside=(q,x,y)=>{let k=false;for(let i=0,j=q.length-1;i<q.length;j=i++)if((q[i][1]>y)!==(q[j][1]>y)&&x<(q[j][0]-q[i][0])*(y-q[i][1])/(q[j][1]-q[i][1])+q[i][0])k=!k;return k};
const regionOf=l=>{const a=areaOf(l),i=AREAS[a][1].indexOf(l);if(REG[a].length<2||i<0)return'';const[X,Y]=SPOTS[a][i],c=CAM[a],t=c.t*Math.PI/180,n=-Y*c.d/(FOCAL*Math.sin(t)+Y*Math.cos(t)),e=X*(c.d+n*Math.cos(t))/FOCAL,r=REG[a].find(r=>r.p.filter(q=>inside(q,c.x+e,c.y+n)).length%2);return r?`<i class="rk" style="--c:${r.c}"></i>${r.n}`:''};
let shown=-1,flight=[];""")
sub('<span class="ar">${AREAS[a][0]}</span><b class="sp1">${isAvg(l)','<span class="ar">${AREAS[a][0]}${regionOf(l)}</span><b class="sp1">${isAvg(l)')
# the flight between two areas gets a stop above the whole area
sub("N=far?60:30,time=far?FLY:PAN,","N=far?(LOOK?120:60):30,time=far?(LOOK?OUT+LOOK+IN:FLY):PAN,")
sub(" const run=(el,f)=>{const m=el.animate"," const stop=far&&LOOK,R=LOOKAT[a],t1=OUT/time,t2=(OUT+LOOK)/time,hop2=Math.hypot(R.x-A.x,R.y-A.y),top2=Math.log(Math.max(hop2*.8,1.7*Math.max(A.d,R.d))/Math.sqrt(A.d*R.d));\n"
" const camS=t=>{if(t<t2){const e=ease(t/t1),r=Math.sin(Math.PI*e);return{x:mix(A.x,R.x,e),y:mix(A.y,R.y,e),h:0,t:mix(A.t,R.t,e),d:Math.exp(mix(Math.log(A.d),Math.log(R.d),e)+top2*r*r)}}const e=ease((t-t2)/(1-t2));return{x:mix(R.x,B.x,e),y:mix(R.y,B.y,e),h:0,t:mix(R.t,B.t,e),d:Math.exp(mix(Math.log(R.d),Math.log(B.d),e))}};\n"
" const lensS=t=>{const w=t<t2?v0:v,q=t<t2?ease(t/t1/.6):1-ease((t-t2)/(1-t2));return{k:Math.exp(mix(Math.log(w.k),Math.log(WIDE),q)),x:w.x*(1-q),y:w.y*(1-q)}};\n"
" const run=(el,f)=>{const m=el.animate")
sub("const view=steps.map(lens);run(plane,(t,i)=>({transform:ground(view[i],cam(t))}));","const view=steps.map(stop?lensS:lens);run(plane,(t,i)=>({transform:ground(view[i],(stop?camS:cam)(t))}));\n if(stop){const n=mapEl.querySelector('.rn');n.innerHTML=regionNames(a);run(n,t=>({opacity:Math.min(soft((t-t1*.96)/.05),1-soft((t-t2)/.05))}))}")
sub(" if(far){go(close[b],"," if(stop){go(close[b],t=>1-soft((t/t1-.1)/.22));go(close[a],t=>soft(((t-t2)/(1-t2)-.72)/.2))}else if(far){go(close[b],")
open('region.html','w').write(s);print(len(s))
