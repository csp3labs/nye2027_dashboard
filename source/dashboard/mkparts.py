# chime.html -> parts.html: "Show on screen" in the menu hides or shows each part of the dashboard, and the others take its place. Runs after mkchime.py, before mkmobile.py
import re,hashlib
s=open('chime.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- parts that can be hidden ---- */
.gone{display:none!important}
.menu,.count{z-index:2}.drawer{z-index:30}
/* --z: the phones grow with their panel. --ox: room kept for the menu and the countdown when they stand on the panel */
.main{--z:1;--ox:0px}.ph{left:calc(50% + var(--ox)/2)}
html:not(.mob) .ph{width:calc(404*var(--u)*var(--z));height:calc(668*var(--u)*var(--z));margin:calc(-334*var(--u)*var(--z)) 0 0 calc(-202*var(--u)*var(--z))}
html:not(.mob) .ph:not([data-at="0"]){width:calc(274*var(--u)*var(--z));height:calc(510*var(--u)*var(--z));margin:calc(-262*var(--u)*var(--z)) 0 0 calc(-137*var(--u)*var(--z))}
html:not(.mob) .ph[data-at="-1"]{transform:translateX(calc(-368*var(--u)*var(--z))) rotateY(14deg)}html:not(.mob) .ph[data-at="1"]{transform:translateX(calc(368*var(--u)*var(--z))) rotateY(-14deg)}
.main.over{--ox:calc(378*var(--u))}.main.over .now{left:calc(404*var(--u))}
/* the charts alone in the middle */
html:not(.mob) .charts.big{zoom:1.9;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:calc(36*var(--u)) repeat(2,minmax(0,1fr))}
.drawer .col+.col{gap:calc(9*var(--u))}.drawer .col+.col :is(.opt) :is(button,a){height:calc(52*var(--u))}.drawer .col+.col h4{margin-top:calc(2*var(--u))}
.mob .drawer .col+.col :is(.opt) :is(button,a){height:calc(58*var(--u))}
'''+s[i:]
sub('<button id="sch" aria-pressed="true">Show chat</button>','')
sub('Tile names only</button></div>\n','Tile names only</button></div>\n<h4>Show on screen</h4><div class="opt" id="shw"></div>\n')
sub("$('#sch').addEventListener('click',()=>{const o=$('.chat').classList.toggle('off');$('#sch').setAttribute('aria-pressed',!o);if(!o)toEnd()});","")
sub("if($('.chat').classList.contains('off'))$('#sch').click();","if(HIDE.has('chat'))showPart('chat');")
sub("if(BACK.chat===false)$('#sch').click();","")
sub("const on=$('.chat').classList.contains('off');try{","try{");sub("run,at,chat:!on,","run,at,")
# ---- the parts ----
sub("/* ============ OPENING ============","""/* ============ SHOW ON SCREEN ============
   Each part can be hidden on this device; the choice is kept until it is changed. The menu button always stays. Test results have the middle; without them the
   video takes it, then the charts, then the chat. Without the map, the menu and the countdown stand on the middle panel. A hidden part keeps running:
   the last-minute chimes and the midnight show come with or without the countdown. */
const PARTS=[['count','Countdown'],['map','Map'],['main','Test results'],['charts','Charts'],['video','Video'],['chat','Chat'],['tick','Ticker']],partOf=k=>$('.screen>.'+k);
const HIDE=new Set((()=>{try{const v=JSON.parse(localStorage.getItem('nye_hide')||'[]');return Array.isArray(v)?v.filter(k=>PARTS.some(p=>p[0]===k)):[]}catch{return[]}})());
const arrange=()=>{const scr=$('#screen'),on=k=>!HIDE.has(k),st=scr.style;for(const[k]of PARTS)partOf(k).classList.toggle('gone',!on(k));
 $('#shw').innerHTML=PARTS.map(([k,n])=>`<button data-p="${k}" aria-pressed="${on(k)}">${n}</button>`).join('')+(HIDE.size?'<button data-p="">Show all</button>':'');
 const hero=['main','video','charts','chat'].find(on)||'',over=!mob()&&!on('map')&&(hero==='main'||hero==='video');
 $('.main').classList.toggle('over',over);partOf('charts').classList.toggle('big',!mob()&&hero==='charts');
 for(const k of['menu','count'])$('.'+k).style.gridArea='';
 if(!HIDE.size){st.gridTemplateAreas=st.gridTemplateRows=st.gridTemplateColumns='';return size()}
 if(mob()){st.gridTemplateRows=st.gridTemplateColumns='';st.gridTemplateAreas=[on('count')?'"menu count"':'"menu menu"',...['main','map','charts','video','chat'].filter(on).map(k=>`"${k} ${k}"`)].join(' ');return size()}
 const side=['video','chat'].filter(k=>on(k)&&k!==hero),low=on('charts')&&hero!=='charts',mid=hero||'.',left=on('map')?'map':over?mid:'.',px=n=>`calc(${n}*var(--u))`;
 const rows=[[over?mid:'menu',mid,side[0]],[over?mid:on('count')?'count':left,mid,side[0]],[over?mid:on('count')?'count':left,mid,side.at(-1)],[left,mid,side.at(-1)]];
 if(low)rows.push([over?'charts':left,'charts',side.at(-1)]);if(on('tick'))rows.push(['tick','tick',side.length?'tick':undefined]);
 st.gridTemplateAreas=rows.map(r=>`"${r.filter(Boolean).join(' ')}"`).join(' ');st.gridTemplateColumns=`${px(360)} minmax(0,1fr)${side.length?' '+px(420):''}`;
 st.gridTemplateRows=[px(88),px(150),px(10),'minmax(0,1fr)',...(low?[px(240)]:[]),...(on('tick')?[px(80)]:[])].join(' ');
 if(over){$('.menu').style.gridArea='1/1/2/2';$('.count').style.gridArea='2/1/4/2'}
 size()};
/* the phones fill their panel, up to one and a half times their usual size */
const size=()=>{const m=$('.main'),snap=z=>z<1.03?1:z,u=$('#screen').offsetWidth/1920;if(mob()||!m.offsetWidth)return;const w=m.offsetWidth/u-(m.classList.contains('over')?378:0);m.style.setProperty('--z',HIDE.size?snap(Math.min(1.5,m.offsetHeight/u/706,w/1062)).toFixed(3):'1')};
const showPart=k=>{const tick=HIDE.has('tick');if(!k)HIDE.clear();else if(!HIDE.delete(k))HIDE.add(k);try{localStorage.setItem('nye_hide',JSON.stringify([...HIDE]))}catch{}arrange();wideCharts();traffic();
 if(tick!==HIDE.has('tick'))restartTicker();if(shown>=0)names(shown);dispatchEvent(new Event('resize'))};
$('#shw').addEventListener('click',e=>{const b=e.target.closest('button');if(b)showPart(b.dataset.p)});
/* turning a tablet changes between the two views: set the places again once the new view is on */
let view=mob();const refit=()=>{if(mob()!==view){view=mob();arrange()}else size();wideCharts();traffic()};addEventListener('resize',()=>setTimeout(refit));new MutationObserver(()=>{if(mob()!==view)refit()}).observe(document.documentElement,{attributes:true,attributeFilter:['class']});
arrange();wideCharts();
/* ============ OPENING ============""")
sub("let at=0;const list=PANELS.map(","let at=0;const list=PANELS.filter(([sel])=>$(sel)?.offsetParent).map(")
# ---- the lines of the charts use the whole width of their tile ----
sub("const tile1=(","let wide1=214,wide2=216;const wideCharts=()=>{wide1=214;wide2=216;const e=$('#charts'),W=e.getBoundingClientRect().width/($('#screen').getBoundingClientRect().width/1920);if(!HIDE.size||mob()||!W)return;const big=e.classList.contains('big'),w=W/(big?1.9:1);wide1=Math.max(120,Math.round(big?(w-18)/2-38:214+(w-1064)/4));wide2=Math.max(120,Math.round(big?w-308:216+(w-1064)/2))};\nconst tile1=(")
sub("q=pathOf(v,m,214,52)","q=pathOf(v,m,wide1,52)");sub('viewBox="0 0 216 60"','viewBox="0 0 ${wide1+2} 60" style="width:calc(${wide1+2}*var(--u))"');sub("L214 60L0 60Z","L${wide1} 60L0 60Z")
sub("r.q=pathOf(r.v,m,216,136)","r.q=pathOf(r.v,m,wide2,136)");sub('viewBox="0 0 262 150"','viewBox="0 0 ${wide2+46} 150" style="width:calc(${wide2+46}*var(--u))"');sub("M0 149H216","M0 149H${wide2}");sub('<text x="226"','<text x="${wide2+10}"')
# ---- the ticker stands still while it is hidden ----
sub("function crawl(){const need=","const restartTicker=()=>{if(move){move.onfinish=null;move.cancel();move=null}rail.replaceChildren();made=at;crawl()};\nfunction crawl(){if(HIDE.has('tick'))return;const need=")
sub("run?move.play():move.pause()","run?move?.play():move?.pause()")
# no ding while the phones are hidden
sub("const ding=()=>{const d=","const ding=()=>{if(HIDE.has('main'))return;const d=")
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('parts.html','w').write(s);print(len(s))
