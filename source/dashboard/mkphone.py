# phone view, one column for upright phones and tablets: chat.html -> phone.html. The big screen layout is not touched
s=open('chat.html').read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
css='''
/* ---- phone view: html.mob is set on upright screens up to 1100 px wide. --u is 1/560 of the column, --mu the unit of the map ---- */
.mb{display:none}
html.mob,.mob body{height:auto;overflow:visible}.mob body{overflow-x:clip}
.mob .screen{position:relative;left:auto;top:auto;translate:none;scale:none!important;width:calc(560*var(--u));height:auto;margin:0 auto;padding:calc(12*var(--u)) calc(16*var(--u)) calc(104*var(--u));gap:calc(16*var(--u)) calc(12*var(--u));grid-template-columns:minmax(0,1fr) auto;grid-template-rows:none;grid-auto-rows:auto;grid-template-areas:"menu count" "main main" "map map" "charts charts" "video video" "chat chat"}
.mob body::before{content:"";position:fixed;inset:0 0 auto;height:calc(106*var(--u));background:linear-gradient(#050817 82%,transparent);z-index:6}
.mob :is(.menu,.count){position:sticky;top:calc(10*var(--u));height:calc(84*var(--u));z-index:7;border-radius:calc(22*var(--u))}
.mob .menu{gap:calc(12*var(--u));padding:0 calc(14*var(--u))}.mob .menu b{font-size:calc(36*var(--u))}.mob .brg{width:calc(64*var(--u));height:calc(64*var(--u));justify-content:center}.mob .brg i{width:calc(38*var(--u))}
.mob .count{padding:calc(9*var(--u)) calc(20*var(--u));text-align:right}.mob .count p{display:block;font-size:calc(24*var(--u));line-height:1}.mob .count p span{display:none}.mob .count p b{font-weight:600;color:var(--soft)}.mob .count strong{font-size:calc(42*var(--u));line-height:1.08;letter-spacing:-.03em}
/* results: places on top, the phone, then the operators */
.mob .main{height:calc(920*var(--u));touch-action:pan-y}.mob .main :is(.now,.turn){display:none}
.mob .mloc{display:flex;position:absolute;z-index:5;left:0;right:0;top:0;gap:calc(10*var(--u));padding:calc(14*var(--u)) calc(16*var(--u));overflow-x:auto;scrollbar-width:none;touch-action:pan-x}.mloc::-webkit-scrollbar{display:none}
.mloc button,.mop button{flex:none;height:calc(62*var(--u));padding:0 calc(22*var(--u));border-radius:calc(31*var(--u));border:calc(2*var(--u)) solid #35529f;background:rgba(8,14,46,.82);white-space:nowrap;font-size:calc(27*var(--u))}.mloc button[aria-pressed=true],.mop button[aria-pressed=true]{background:#6a2fe0;border-color:#c9a8ff}
.mob .mop{display:grid;grid-template-columns:repeat(3,1fr);gap:calc(10*var(--u));position:absolute;z-index:5;left:calc(16*var(--u));right:calc(16*var(--u));bottom:calc(50*var(--u))}.mop button{text-align:center;padding:0}
.mob .sd{left:0;right:0;bottom:calc(10*var(--u));text-align:center;font-size:calc(24*var(--u))}
.mob .ph{top:calc(442*var(--u));width:calc(424*var(--u));height:calc(701*var(--u));margin:calc(-350*var(--u)) 0 0 calc(-212*var(--u))}.mob .ph:not([data-at="0"]){width:calc(274*var(--u));height:calc(510*var(--u));margin:calc(-255*var(--u)) 0 0 calc(-137*var(--u))}
.mob .ph[data-at="-1"]{transform:translateX(calc(-376*var(--u))) rotateY(14deg)}.mob .ph[data-at="1"]{transform:translateX(calc(376*var(--u))) rotateY(-14deg)}
/* map: the same map drawn larger, without the small overview (the places are at the top of the page) */
.mob .map{--u:var(--mu);height:calc(500*var(--mu));border-width:2px;border-radius:calc(18*var(--mu))}.mob .map .ov{display:none}.mob .mp .ft{padding:calc(34*var(--u)) calc(16*var(--u)) calc(12*var(--u))}
.mob .mp .ar{font-size:calc(20*var(--u))}.mob .mp .sp1{font-size:calc(31*var(--u))}.mob .mp .cr{font-size:calc(11*var(--u))}.mob .mp .n{top:auto;bottom:calc(16*var(--u))}
.mob .mp .cl .pt span{font-size:calc(20*var(--u))}.mob .mp .cl .lm span{font-size:calc(18*var(--u))}.mob .mp .cl .lm svg{width:calc(15*var(--u));height:calc(17*var(--u))}
.mob .charts{grid-template-columns:repeat(2,minmax(0,1fr));gap:calc(14*var(--u))}.mob .ch{height:calc(240*var(--u))}
.mob .video{aspect-ratio:16/9}
.mob .chat{height:min(calc(840*var(--u)),calc(100svh - 212*var(--u)));min-height:calc(560*var(--u));scroll-margin:calc(108*var(--u)) 0 0}.mob .pinm{display:none}.mob .msgs{overscroll-behavior:auto;font-size:calc(27*var(--u))}
.mob .rxa{padding:calc(16*var(--u));margin:calc(-12*var(--u)) calc(-12*var(--u)) calc(-12*var(--u)) 0}.mob .rxr button{padding:calc(10*var(--u)) calc(15*var(--u))}.mob .rxp button{padding:calc(12*var(--u))}.mob .qrx button{padding:calc(13*var(--u)) 0}
.mob .ctf{grid-template-columns:minmax(0,1fr) auto}.mob .ctf #ctn{display:block}.mob .ctf :is(input,#ctg){height:calc(66*var(--u));border-radius:calc(33*var(--u));font-size:max(16px,calc(27*var(--u)))}
.mob .chat.off{height:auto;min-height:0}
/* always in reach: the ticker, and a button to the chat */
.mob .tick{position:fixed;left:0;right:0;bottom:0;z-index:7;height:calc(82*var(--u));border-radius:0;border-width:calc(2*var(--u)) 0 0}
.mob .tick .lb{width:calc(268*var(--u));padding:0 calc(10*var(--u));gap:calc(10*var(--u))}.mob .tick .lb p{font-size:calc(22*var(--u))}.mob .tick .lb b{font-size:calc(21*var(--u));letter-spacing:-.03em}.mob .tick .lg{width:calc(62*var(--u));height:calc(44*var(--u));border-radius:calc(9*var(--u))}
.mob .tick .o{font-size:calc(38*var(--u));gap:calc(12*var(--u))}.mob .tick .o>img{height:calc(36*var(--u))}.mob .tick .o>img[alt=Globe]{height:calc(44*var(--u))}.mob .tick .o :is(.ok,.ko){font-size:calc(30*var(--u))}.mob .tick .it{gap:calc(38*var(--u));padding-right:calc(44*var(--u))}.mob .tick .mk{width:calc(48*var(--u))}.mob .tick .mk svg{width:calc(28*var(--u));height:calc(33*var(--u))}
.mob .gochat{display:flex;align-items:center;gap:calc(9*var(--u));position:fixed;z-index:8;right:0;bottom:0;height:calc(82*var(--u));padding:0 calc(18*var(--u)) 0 calc(16*var(--u));background:#6a2fe0;border-left:calc(2*var(--u)) solid #c9a8ff;box-shadow:calc(-8*var(--u)) 0 calc(20*var(--u)) #080e27;font-size:calc(27*var(--u));font-weight:700;transition:opacity .25s,visibility .25s}.gochat svg{width:calc(34*var(--u));height:calc(34*var(--u))}
.mob .gochat.gone{opacity:0;visibility:hidden}.mob.typing :is(.tick,.gochat){visibility:hidden}
.mob .drawer{position:fixed;inset:calc(10*var(--u));width:auto;max-width:calc(540*var(--u));z-index:20;overflow-y:auto;overscroll-behavior:contain}.mob .drawer :is(#full,#blocks){display:none}.mob .opt button{height:calc(64*var(--u));border-radius:calc(32*var(--u))}
@media(prefers-reduced-motion:reduce){.gochat{transition:none!important}}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
sub('<div class="now" id="now"></div>','<div class="now" id="now"></div><div class="mb mloc" id="mLoc" aria-label="Test location"></div>')
sub('<span class="sd">Sample data</span>','<div class="mb mop" id="mOp" aria-label="Operator"></div><span class="sd">Sample data</span>')
sub('</aside>\n</div>','</aside>\n<button class="mb gochat" id="goChat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v12H11l-5 4v-4H4z"/></svg>Chat</button>\n</div>')
# the places and operators on the phone view follow the ones in the menu
sub("document.querySelectorAll('#fOp button').forEach((b,i)=>b.setAttribute('aria-pressed',i===front))","document.querySelectorAll('#fOp button,#mOp button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.o===front))")
sub("$('#fOp').innerHTML=","$('#mOp').innerHTML=$('#fOp').innerHTML=")
sub("""$('#fLoc').innerHTML=LOCS.map((n,i)=>`<button data-l="${i}" aria-pressed="${i===loc}">${n}</button>`).join('');tick()}""","""$('#mLoc').innerHTML=$('#fLoc').innerHTML=ORDER.map(i=>`<button data-l="${i}" aria-pressed="${i===loc}">${LOCS[i]}</button>`).join('');centre();tick()}""")
sub("let loc=0,front=0,","""const mob=()=>document.documentElement.classList.contains('mob');
/* phone view: keep the current place in the middle of the row of places */
const centre=()=>{const r=$('#mLoc'),b=r.children[loc];if(b&&mob())r.scrollLeft=b.offsetLeft-(r.clientWidth-b.offsetWidth)/2};
let loc=0,front=0,""")
sub("const restart=()=>{if(timer)auto(true)};","const HOLD=60000; /* phone view: after a tap or a swipe, the cycle waits this long */\nconst restart=()=>{if(!timer)return;auto(true);if(mob()){clearInterval(timer);timer=setTimeout(()=>auto(true),HOLD)}};")
sub("document.addEventListener('keydown',e=>{if(/^","""/* phone view: swipe the phones, close the menu after a choice, and a button to the chat */
{let x0=0,y0=0,on=false;const m=$('.main');m.addEventListener('touchstart',e=>{const t=e.touches[0];on=mob()&&e.touches.length===1&&!e.target.closest('.mloc,.mop');x0=t.clientX;y0=t.clientY},{passive:true});
m.addEventListener('touchend',e=>{if(!on)return;on=false;const t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;if(Math.abs(dx)>40&&Math.abs(dx)>1.5*Math.abs(dy))turn(dx<0?1:-1)},{passive:true});
$('#drawer').addEventListener('click',e=>{const b=e.target.closest('button');if(b&&mob()&&(b.dataset.l||b.dataset.o))setTimeout(menu,150,false)});
$('#goChat').addEventListener('click',()=>{if($('.chat').classList.contains('off'))$('#sch').click();$('.chat').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})});
new IntersectionObserver(q=>$('#goChat').classList.toggle('gone',q[q.length-1].isIntersecting),{rootMargin:'0px 0px -35% 0px'}).observe($('.chat'));
const typing=()=>document.documentElement.classList.toggle('typing',$('#ctf').contains(document.activeElement));$('#ctf').addEventListener('focusin',typing);$('#ctg').addEventListener('mousedown',e=>e.preventDefault()); /* the keyboard stays open after Send */
$('#ctf').addEventListener('focusout',()=>setTimeout(typing,50));addEventListener('resize',()=>setTimeout(centre,300));document.fonts.ready.then(centre)}
document.addEventListener('keydown',e=>{if(/^""")
sub("/($('#screen').offsetWidth/1920)/SPEED","/($('#screen').offsetWidth/(mob()?560:1920))/SPEED")
sub("let rz;addEventListener('resize',()=>{clearTimeout(rz);","let rz,rw=innerWidth;addEventListener('resize',()=>{if(mob()&&rw===innerWidth)return;rw=innerWidth;clearTimeout(rz);")
# emoji: on a phone they rise along the right edge
sub("const r=$('.main').getBoundingClientRect(),z=r.height*.075*","const r=mob()?{left:innerWidth*.6,width:innerWidth*.38,height:innerHeight*.8,bottom:innerHeight*.86}:$('.main').getBoundingClientRect(),z=r.height*.075*")
i=s.index("<script>\n(()=>{const st=document.querySelector('#page,#screen')");j=s.index('</script>',i)
s=s[:i]+"""<script>
/* PHONE_VIEW: false shows the big screen layout on every device; true gives upright phones and tablets the one-column view */
const PHONE_VIEW=false;
/* upright screens up to 1100 px wide get the phone view; everything else the big screen, shrunk as a whole when small. A keyboard that opens changes only the height, so the view stays */
(()=>{const st=document.querySelector('#screen'),h=document.documentElement;let w0=0,mob=false;const fit=()=>{if(innerWidth!==w0||!mob)mob=PHONE_VIEW&&innerWidth<=1100&&innerHeight>innerWidth;w0=innerWidth;h.classList.toggle('mob',mob);const k=Math.min(innerWidth/1920,innerHeight/1080),small=k>0&&k<.75,u=Math.min(h.clientWidth,640)/560;
h.style.setProperty('--u',mob?u+'px':small?'1px':'min(100vw/1920,100vh/1080)');h.style.setProperty('--mu',(528*u-4)/356+'px');st.style.scale=!mob&&small?k:''};addEventListener('resize',fit);fit()})();
"""+s[j:]
open('phone.html','w').write(s);print(len(s))
