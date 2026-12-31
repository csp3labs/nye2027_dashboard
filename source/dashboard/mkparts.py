# chime.html -> parts.html: each panel has a button that hides it, and the others take its place. The menu lists the hidden panels to bring them back. Runs after mkchime.py, before mkmobile.py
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
.main{--z:1;--zc:1;--oy:0;--sx:0;--ox:0px}.ph{left:calc(50% + var(--ox)/2)}
html:not(.mob) .ph{width:calc(404*var(--u)*var(--z));height:calc(668*var(--u)*var(--z));margin:calc(-334*var(--u)*var(--z)) 0 0 calc(-202*var(--u)*var(--z))}
html:not(.mob) .ph:not([data-at="0"]){width:calc(274*var(--u)*var(--z));height:calc(510*var(--u)*var(--z));margin:calc(-262*var(--u)*var(--z)) 0 0 calc(-137*var(--u)*var(--z))}
/* --zc: the front phone grows up to a fifth more than the others where the panel is tall (the charts are hidden). It moves down a little (--oy), under the logos, and the others move apart (--sx) */
html:not(.mob) .ph[data-at="0"]{width:calc(404*var(--u)*var(--zc));height:calc(668*var(--u)*var(--zc));margin:calc((var(--oy) - 334*var(--zc))*var(--u)) 0 0 calc(-202*var(--u)*var(--zc))}
html:not(.mob) .ph[data-at="-1"]{transform:translateX(calc(-1*(368 + var(--sx))*var(--u)*var(--z))) rotateY(14deg)}html:not(.mob) .ph[data-at="1"]{transform:translateX(calc((368 + var(--sx))*var(--u)*var(--z))) rotateY(-14deg)}
.main.over{--ox:calc(378*var(--u))}.main.over .now{left:calc(404*var(--u))}
/* the hide button of a panel: there while the mouse moves or just after a touch, and with the keyboard. Never in the way on an unattended screen */
.hb{position:absolute;z-index:20;right:calc(10*var(--u));top:calc(10*var(--u));width:max(calc(46*var(--u)),calc(38px/var(--ks,1)));height:max(calc(46*var(--u)),calc(38px/var(--ks,1)));display:grid;place-items:center;padding:0;border:max(calc(2*var(--u)),1.5px) solid #d9c4ff;border-radius:50%;background:#40209c;color:#fff;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .25s}
.hb svg{width:62%;height:62%}.awake .hb,.hb:focus-visible{opacity:1;pointer-events:auto}.hb:hover{background:#6a2fe0}.hb:focus-visible{outline:calc(3*var(--u)) solid #fff;outline-offset:calc(2*var(--u))}
.blocks .hb{display:none}
.main>.hb{right:auto;left:calc(14*var(--u));top:calc(66*var(--u))}.main.over>.hb{left:calc(392*var(--u))}.mob .main>.hb{left:auto;right:calc(10*var(--u));top:calc(92*var(--u))}
.tick>.hb{top:50%;translate:0 -50%}.charts{position:relative}.charts .hb{top:calc(-5*var(--u))}.charts.big .hb{scale:.53;transform-origin:100% 0}
.hid[hidden]{display:none}.hid{display:contents}
/* the charts alone in the middle */
html:not(.mob) .charts.big{zoom:1.9;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:calc(36*var(--u)) repeat(2,minmax(0,1fr))}
.drawer .col+.col{gap:calc(9*var(--u))}.drawer .col+.col :is(.opt) :is(button,a){height:calc(52*var(--u))}.drawer .col+.col h4{margin-top:calc(2*var(--u))}
.mob .drawer .col+.col :is(.opt) :is(button,a){height:calc(58*var(--u))}
'''+s[i:]
sub('<button id="sch" aria-pressed="true">Show chat</button>','')
sub('Tile names only</button></div>\n','Tile names only</button></div>\n<div class="hid" id="hid" hidden><h4>Hidden panels<small>tap to show</small></h4><div class="opt" id="shw"></div></div>\n')
sub("$('#sch').addEventListener('click',()=>{const o=$('.chat').classList.toggle('off');$('#sch').setAttribute('aria-pressed',!o);if(!o)toEnd()});","")
sub("if($('.chat').classList.contains('off'))$('#sch').click();","if(HIDE.has('chat'))showPart('chat');")
sub("if(BACK.chat===false)$('#sch').click();","")
sub("const on=$('.chat').classList.contains('off');try{","try{");sub("run,at,chat:!on,","run,at,")
# ---- the button of a panel ----
sub("const TF_TURN=",'''const hideButton=k=>{const n={count:'countdown',map:'map',main:'test results',charts:'charts',video:'video',chat:'chat',tick:'ticker'}[k];return`<button type="button" class="hb" data-h="${k}" aria-label="Hide ${n}" title="Hide ${n}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.900 5.200A10 10 0 0 1 12 5c6 0 9.500 7 9.500 7a17 17 0 0 1-2.700 3.600M6.300 6.800A16 16 0 0 0 2.500 12S6 19 12 19a9.500 9.500 0 0 0 4.900-1.400M10 10.100a2.800 2.800 0 0 0 3.900 3.900M3 3l18 18"/></svg></button>`};\nconst TF_TURN=''')
sub("${TF_SAMPLE?'<em>Sample data</em>':''}</div>`","${TF_SAMPLE?'<em>Sample data</em>':''}</div>${hideButton('charts')}`")
sub("copy.querySelectorAll('script,.drawer,.toast,.cards')","copy.querySelectorAll('script,.drawer,.toast,.cards,.hb')")
# ---- the parts ----
sub("/* ============ OPENING ============","""/* ============ HIDE A PANEL ============
   Each panel can be hidden on this device with its own button; the choice is kept until it is changed. The menu button always stays. Test results have the middle; without them the
   video takes it, then the charts, then the chat. Without the map, the menu and the countdown stand on the middle panel. A hidden part keeps running:
   the last-minute chimes and the midnight show come with or without the countdown. */
const PARTS=[['count','Countdown'],['map','Map'],['main','Test results'],['charts','Charts'],['video','Video'],['chat','Chat'],['tick','Ticker']],partOf=k=>$('.screen>.'+k);
const HIDE=new Set((()=>{try{const v=JSON.parse(localStorage.getItem('nye_hide')||'[]');return Array.isArray(v)?v.filter(k=>PARTS.some(p=>p[0]===k)):[]}catch{return[]}})());
/* Every panel starts visible (the charts again since 31 December 2026). HIDE0 is what a screen starts without, SHOW0 what it gets back even if it was
   saved as hidden; HIDEV is raised when either changes, so screens with a saved choice take the change once and keep their own choice after that */
const HIDE0=[],SHOW0=['charts'],HIDEV='3';try{if(localStorage.getItem('nye_hide_v')!==HIDEV){HIDE0.forEach(k=>HIDE.add(k));SHOW0.forEach(k=>HIDE.delete(k));localStorage.setItem('nye_hide',JSON.stringify([...HIDE]));localStorage.setItem('nye_hide_v',HIDEV)}}catch{HIDE0.forEach(k=>HIDE.add(k))}
const arrange=()=>{const scr=$('#screen'),on=k=>!HIDE.has(k),st=scr.style;for(const[k]of PARTS)partOf(k).classList.toggle('gone',!on(k));
 $('#hid').hidden=!HIDE.size;$('#shw').innerHTML=PARTS.filter(p=>!on(p[0])).map(([k,n])=>`<button data-p="${k}">${n}</button>`).join('')+(HIDE.size>1?'<button data-p="">Show all</button>':'');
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
const size=()=>{const sc=$('#screen');sc.style.setProperty('--ks',sc.getBoundingClientRect().width/sc.offsetWidth||1); /* a small window shows the sheet shrunk: the buttons keep a size a finger can hit */
 const m=$('.main'),snap=z=>z<1.03?1:z,u=$('#screen').offsetWidth/1920;if(mob()||!m.offsetWidth)return;const w=m.offsetWidth/u-(m.classList.contains('over')?378:0);const h=m.offsetHeight/u,z=HIDE.size?snap(Math.min(1.5,h/706,w/1062)):1,c=HIDE.size?Math.max(z,Math.min(z*1.2,(h-158)/668)):1,more=c>z*1.03;
 for(const[k,v]of[['--z',z.toFixed(3)],['--zc',(more?c:z).toFixed(3)],['--oy',more?12:0],['--sx',more?12:0]])m.style.setProperty(k,v)};
const showPart=k=>{const tick=HIDE.has('tick');if(!k)HIDE.clear();else if(!HIDE.delete(k))HIDE.add(k);try{localStorage.setItem('nye_hide',JSON.stringify([...HIDE]))}catch{}arrange();wideCharts();traffic();
 if(tick!==HIDE.has('tick'))restartTicker();if(shown>=0)names(shown);dispatchEvent(new Event('resize'))};
for(const[k]of PARTS)if(k!=='charts')partOf(k).insertAdjacentHTML('beforeend',hideButton(k)); /* the charts are drawn again and again, with their button */
document.addEventListener('click',e=>{const b=e.target.closest('.hb');if(!b)return;e.stopPropagation();e.preventDefault();const k=b.dataset.h;b.blur();showPart(k);toast(PARTS.find(p=>p[0]===k)[1]+' hidden. Bring it back from the menu.',5000)},true);
{let t=0;const wake=()=>{document.documentElement.classList.add('awake');clearTimeout(t);t=setTimeout(()=>document.documentElement.classList.remove('awake'),4000)};
 document.addEventListener('pointermove',e=>{if(e.pointerType==='mouse'&&(e.movementX||e.movementY))wake()},{passive:true});
 /* a touch: only after it has ended, so that the first tap never lands on a button that was not there yet */
 for(const n of['touchend','touchcancel'])document.addEventListener(n,()=>setTimeout(wake,400),{passive:true})}
$('#shw').addEventListener('click',e=>{const b=e.target.closest('button');if(b){showPart(b.dataset.p);toast('',1)}});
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
