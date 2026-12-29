# ticker bar along the bottom: final.html (dashboard with map) -> dash.html
import re
s=open('final.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
css='''
/* ---- ticker bar, and the room for it ---- */
.screen{padding:calc(12*var(--u)) calc(20*var(--u));gap:calc(14*var(--u)) calc(18*var(--u));grid-template-rows:calc(88*var(--u)) calc(150*var(--u)) minmax(0,1fr) calc(240*var(--u)) calc(80*var(--u));grid-template-areas:"menu main video" "count main video" "map main chat" "map charts chat" "tick tick tick"}
.ph{width:calc(404*var(--u));height:calc(668*var(--u));margin:calc(-334*var(--u)) 0 0 calc(-202*var(--u))}.ph:not([data-at="0"]){width:calc(274*var(--u));height:calc(510*var(--u));margin:calc(-262*var(--u)) 0 0 calc(-137*var(--u))}
.ch{padding-top:calc(8*var(--u))!important;padding-bottom:0!important}.ch .ln{height:calc(182*var(--u))!important;width:auto!important;max-width:100%}
.mp .pc{inset:calc(-22*var(--u)) 0 auto;height:auto;aspect-ratio:720/1532}
.drawer{top:calc(12*var(--u));bottom:calc(12*var(--u))}
.tick{grid-area:tick;display:flex;align-items:stretch;border-radius:calc(22*var(--u))}
.tick .lb{flex:none;width:calc(512*var(--u));display:flex;align-items:center;gap:calc(18*var(--u));padding:0 calc(22*var(--u)) 0 calc(12*var(--u));background:linear-gradient(100deg,#4b22b4,#6b35e0);box-shadow:calc(8*var(--u)) 0 calc(20*var(--u)) #080e27;z-index:1;white-space:nowrap;line-height:1.08}.tick .lb.tx{padding-left:calc(28*var(--u))}
.tick .lb b{display:block;font-size:calc(38*var(--u));font-weight:800;letter-spacing:-.02em}.tick .lb p{font-size:calc(28*var(--u));font-weight:700;color:#e6dcff}.tick .lb p small{font-size:1em;font-weight:500;margin-left:.35em}
.tick .lg{flex:none;width:calc(104*var(--u));height:calc(62*var(--u));border-radius:calc(12*var(--u));background:#fff;overflow:hidden;padding:calc(4*var(--u))}.tick .lg.full{padding:0}.tick .lg.full img{object-fit:cover}
.tick .vw{flex:1;min-width:0;overflow:hidden;position:relative}
/* the crawl: one block per item, each led by a pin that marks where its location starts */
.tick .rn{position:absolute;left:0;top:0;height:100%;display:flex;will-change:transform}
.tick .it{flex:none;display:flex;align-items:center;gap:calc(64*var(--u));padding-right:calc(72*var(--u));white-space:nowrap;line-height:1}
.tick .mk{flex:none;align-self:stretch;width:calc(66*var(--u));display:grid;place-items:center;background:#6b35e0;margin-right:calc(-10*var(--u))}.tick .mk svg{width:calc(38*var(--u));height:calc(44*var(--u));fill:#fff}
.tick .o{display:flex;align-items:center;gap:calc(18*var(--u));font-size:calc(50*var(--u));font-weight:900;letter-spacing:-.04em}.tick .o>img{flex:none;width:auto;height:calc(48*var(--u))}.tick .o>img[alt=Globe]{height:calc(58*var(--u))}
.tick .o .ok{color:#2fdc8b;display:flex;align-items:center;gap:calc(8*var(--u));font-size:calc(40*var(--u));letter-spacing:-.02em}.tick .o .ko{display:flex;align-items:center;gap:calc(8*var(--u));background:#d3233a;border-radius:calc(14*var(--u));padding:calc(5*var(--u)) calc(10*var(--u));font-size:calc(40*var(--u));letter-spacing:-.02em}
.tick .o svg{width:calc(38*var(--u));height:calc(38*var(--u));flex:none}.tick .o :is(.ok svg,.fc){fill:none;stroke:currentColor;stroke-width:4.5;stroke-linecap:round;stroke-linejoin:round}.tick .o .ok svg{stroke-width:7}
.tick .ko span{width:calc(46*var(--u));height:calc(46*var(--u));border-radius:calc(10*var(--u));background:#fff;overflow:hidden;flex:none}.tick .ko span svg{width:100%;height:100%;display:block}.tick .ko.many{gap:calc(5*var(--u));font-size:calc(34*var(--u));padding:calc(5*var(--u)) calc(7*var(--u))}.tick .ko.many span{width:calc(38*var(--u));height:calc(38*var(--u))}.tick .ko.many .fc{width:calc(32*var(--u));height:calc(32*var(--u))}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
i=s.index('<aside');s=s[:i]+'<section class="tile tick" id="tick" aria-label="Latest results from all test spots"><div class="lb" id="tkl"></div><div class="vw"><div class="rn" id="tkr"></div></div><div class="name">Ticker<small>latest results, all spots</small></div></section>\n'+s[i:]
sub('<button id="full"','<button id="run" aria-pressed="true">Move ticker</button><button id="full"')
js='''
/* ---- ticker: one category at a time from every spot: each speed test's download, upload and RTT, then apps, then services ---- */
const CATS=[...TESTS.flatMap((t,i)=>[['down','DL','dl','Mbps'],['up','UL','ul','Mbps'],['ping','RTT','pg','ms']].map(([k,n,c,u])=>({test:t,n,c,u,val:o=>`<span class="${c}">${o.speed[i][k]}</span>`}))),...[['Apps',0,4],['Services',4,8]].map(([n,a,b])=>({n,val:o=>{const q=o.apps.slice(a,b),bad=q.filter(x=>!x[1]);return bad.length?`<span class="ko${bad.length>2?' many':''}">${bad.length}/${q.length}${SAD}${bad.map(([t])=>`<span>${t==='SMS'?SMS:`<img src="${LOGO[t]}" alt="${t}">`}</span>`).join('')}</span>`:`<span class="ok">${YES}ALL OK</span>`}}))];
const tkLogo=t=>t?`<span class="lg${t==='Ookla'?' full':''}"><img src="${LOGO[t]}" alt="${t}"></span>`:'';
const SPEED=110; /* crawl speed in 1920-wide screen units per second: lower is slower */
/* everything the ticker shows, in order. Each entry has a tag and a title for the purple box, and a body for the crawl.
   To show something else, add an entry: {logo:'',tag:'News',title:'Title in the box',body:()=>'<span class="o">Text</span>'}
   body runs each time the entry comes up, so new results show on its next turn */
const FEED=CATS.flatMap(c=>ORDER.map(l=>[LOCS[l],l]).map(([n,l])=>({logo:c.test,tag:c.n+(c.u?`<small>${c.u}</small>`:''),title:(areaOf(l)===0?'BGC ':'')+n,body:()=>DATA[l].ops.map(o=>`<span class="o"><img src="${LOGO[o.name]}" alt="${o.name}">${c.val(o)}</span>`).join('')})));
let at=0,made=0,move=null,run=true;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,rail=$('#tkr');
const box=f=>{const b=$('#tkl');b.className='lb'+(f.logo?'':' tx');b.innerHTML=`${tkLogo(f.logo)}<div><p>${f.tag}</p><b>${f.title}</b></div>`;if(!calm)b.querySelector('b').animate([{opacity:0,transform:'translateY(50%)'},{opacity:1,transform:'none'}],{duration:450,easing:'ease-out'})};
const add=()=>{const f=FEED[made%FEED.length],d=document.createElement('div');made++;d.className='it';d.innerHTML=`<i class="mk">${PIN}</i>${f.body()}`;rail.append(d)};
/* move the first block out to the left, then hand over to the next one at the moment its pin reaches the box */
function crawl(){const need=rail.parentElement.clientWidth;if(!rail.firstChild)add();const w=rail.firstChild.offsetWidth;while(rail.scrollWidth-w<need)add();
 box(FEED[at]);move=rail.animate([{transform:'none'},{transform:`translateX(${-w}px)`}],{duration:w/($('#screen').offsetWidth/1920)/SPEED*1000,easing:calm?'steps(1)':'linear',fill:'forwards'});if(!run)move.pause();
 move.onfinish=()=>{const done=move;at=(at+1)%FEED.length;rail.firstChild.remove();crawl();done.cancel()}}
$('#run').addEventListener('click',()=>{run=!run;$('#run').setAttribute('aria-pressed',run);run?move.play():move.pause()});
/* after a change of window size, start the current item again at the new size */
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{move.onfinish=null;move.cancel();rail.replaceChildren();made=at;crawl()},250)});
document.fonts.ready.then(crawl);
'''
k=s.rindex('<script>');k=s.rindex('</script>',0,k);k=s.rindex('}',0,k);s=s[:k]+js+s[k:]
open('dash.html','w').write(s);print(len(s))
