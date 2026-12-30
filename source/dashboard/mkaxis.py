# axes for the 4 charts, 4G above 5G, start and end time, a clearer "Trial data" tag: tsheet.html -> axis.html. Runs last, after mktsheet.py
import re,hashlib
s=open('tsheet.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- charts with axes ---- */
.tfs em{height:calc(36*var(--u));padding:0 calc(16*var(--u));border-radius:calc(18*var(--u));background:#26346f;color:#fff;font-weight:700}.tfs em.tr{background:#ffc93d;color:#1a1200;font-weight:800}.tfs em.tr::before{background:#1a1200}
.ch.tf .un{font-size:calc(22*var(--u));font-weight:600;line-height:calc(24*var(--u));color:var(--soft);white-space:nowrap}
.ch:not(.w).tf .pk{height:calc(44*var(--u));line-height:calc(44*var(--u))}.ch:not(.w).tf .at{font-size:calc(22*var(--u));line-height:calc(23*var(--u))}.w.tf .rw b.long{font-size:calc(38*var(--u))}
.ch:not(.w).tf svg{height:calc(98*var(--u));bottom:calc(8*var(--u))}.w.tf svg{height:calc(176*var(--u));bottom:calc(8*var(--u))}
.tf svg text.ax,.w.tf svg text.ax{font:600 21px "Red Hat Display";fill:#c3d0f5}
.w.tf .rw{margin-top:calc(6*var(--u))}.mob .ch{height:calc(248*var(--u))}
'''+s[i:]
# taller charts row; the phones give the room
n=s.count('px(240)');assert n==1;s=s.replace('px(240)','px(298)')
sub("minmax(0,1fr) calc(240*var(--u))","minmax(0,1fr) calc(298*var(--u))",2)
sub("z=HIDE.size?snap(Math.min(1.5,","f=h/706,z=f<.985?f:HIDE.size?snap(Math.min(1.5,");sub("Math.min(z*1.2,(h-158)/668)):1,more","Math.min(z*1.2,(h-158)/668)):z,more")
# in the lower panel the side phones stand a little lower, clear of the logos
sub("margin:calc(-262*var(--u)*var(--z)) 0 0 calc(-137*var(--u)*var(--z))","margin:calc((var(--sy,0) - 262*var(--z))*var(--u)) 0 0 calc(-137*var(--u)*var(--z))")
sub("[['--z',z.toFixed(3)],","[['--z',z.toFixed(3)],['--sy',z<1?12:0],")
# scales
i=s.index('const tile1=(');j=s.index('/* view 2:',i);k=s.index('const tile2=(',j);l=s.index('const hideButton=',k)
s=s[:i]+r"""/* the side axis goes from 0 to a round number just above the peak; the bottom axis from the first to the last time shown */
const roof=m=>{if(!(m>0))return 1;const e=10**Math.floor(Math.log10(m));return e*[1,1.2,1.6,2,3,4,5,6,8,10].find(q=>q*e>=m*.9999)},short=n=>n>=1000?+(n/1000).toFixed(1)+'k':String(+n.toFixed(2)),GY=44,UNIT={GB:'GB every 5 minutes','':'average connected users'};
const axText=(x,y,t,a='start')=>`<text class="ax" x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="${a}">${t}</text>`;
/* side numbers, lines across and times, for a plot w wide and h high that starts at (GY, 8) */
const axes=(w,h,top,[a,b],mid)=>{const ys=mid?[0,top/2,top]:[0,top];let o=ys.map(n=>{const y=8+h-n/top*h;return`<path d="M${GY} ${y}H${GY+w}" stroke="#35529f" stroke-width="2"${n?' stroke-dasharray="3 6"':''}/>`+axText(GY-8,y+7,short(n),'end')}).join('');const y=8+h+26;
 o+=axText(GY-(b>a?6:0),y,clockH(a))+(b>a?axText(GY+w,y,clockH(b),'end'):'');
 if(b>a){const step=[5,10,15,30,60,120].find(q=>(b-a)/6e4/q<=5)*6e4,t=Math.round((a+b)/2/step)*step,x=(t-a)/(b-a)*w;if(x>108&&x<w-108)o+=axText(GY+x,y,clockH(t),'middle')+`<path d="M${(GY+x).toFixed(1)} ${8+h}v6" stroke="#35529f" stroke-width="2"/>`}return o};
const placed=(v,top,w,h,sp)=>pathOf(v,top,w,h,sp).map(([x,y,t])=>[x+GY,y+8,t]);
const tile1=(name,unit,k,v,sp)=>{const c=TF_C[k%2],u=unit?UNIT[unit]:'average connected',nm=`<div class="name">${name}<small>peak</small></div></section>`;if(!v.length)return`<section class="tile ch tf" style="--c:${c}" aria-label="${name}: no data"><h3><u></u>${name}</h3><p class="un">${u}</p><p class="pk no"><b>–</b></p><p class="at">no data yet</p>${nm}`;
 const p=peakOf(v),m=v[p][1],top=roof(m),w=wide1-GY,q=placed(v,top,w,56,sp);return`<section class="tile ch tf" style="--c:${c}" aria-label="${name}, ${u}: peak ${tidy(m,unit)} at ${clockH(v[p][0])}"><h3><u></u>${name}</h3><p class="un">${u}</p><p class="pk"><b>${tidy(m,unit)}</b></p><p class="at">peak at ${clockH(v[p][0])}</p><svg viewBox="0 0 ${wide1+2} 98" style="width:calc(${wide1+2}*var(--u))" aria-hidden="true">${axes(w,56,top,sp)}<path d="${filled(q,64)}" fill="${c}" fill-opacity=".24"/><path d="${drawn(q)}" fill="none" stroke="${c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><path d="M${xy(q[p])}V64" stroke="#fff" stroke-width="2" stroke-dasharray="4 5"/>${dot(q[p])}</svg>${nm}`};
/* view 2: two wide tiles, 4G above 5G */
const tile2=(name,unit,five,four,sp)=>{const A=[['4G',four,TF_C[0]],['5G',five,TF_C[1]]].map(([n,v,c])=>({n,v,c,p:v.length?peakOf(v):-1})),R=A.filter(r=>r.p>=0),top=roof(Math.max(0,...R.map(r=>r.v[r.p][1]))),w=wide2-14;for(const r of R){r.q=placed(r.v,top,w,134,sp);r.y=r.q.at(-1)[1]+9}
 const g=R.length>1?R[1].y-R[0].y:99;if(Math.abs(g)<27){const d=(27-Math.abs(g))/2*(g<0?-1:1);R[1].y+=d;R[0].y-=d}
 return`<section class="tile ch w tf" aria-label="${name}, ${UNIT[unit]}: ${A.map(r=>r.p<0?r.n+' no data':`${r.n} peak ${tidy(r.v[r.p][1],unit)} at ${clockH(r.v[r.p][0])}`).join(', ')}"><h3>${name}<small class="un">${UNIT[unit]}</small></h3>${A.map(r=>r.p<0?`<div class="rw no" style="--c:${r.c}"><u></u><span>${r.n}</span><b>–</b><p class="at">no data yet</p></div>`:`<div class="rw" style="--c:${r.c}"><u></u><span>${r.n}</span><b${tidy(r.v[r.p][1],unit).length>5?' class="long"':''}>${tidy(r.v[r.p][1],unit)}</b><p class="at">peak ${clockH(r.v[r.p][0])}</p></div>`).join('')}<svg viewBox="0 0 ${w+GY+38} 176" style="width:calc(${w+GY+38}*var(--u))" aria-hidden="true">${axes(w,134,top,sp,true)}${R.map(r=>`<path d="${drawn(r.q)}" fill="none" stroke="${r.c}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>`).join('')}${R.map(r=>dot(r.q[r.p])+`<text x="${GY+w+8}" y="${r.y.toFixed(1)}">${r.n}</text>`).join('')}</svg><div class="name">${name}<small>4G and 5G</small></div></section>`};
"""+s[l:]
sub("`as of ${clockH(last)}${","`${sp[0]<last?clockH(sp[0])+' to ':''}${clockH(last)}${")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('axis.html','w').write(s);print(len(s))
