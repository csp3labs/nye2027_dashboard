# the Live sign beside NYE 2027 and the flip-card countdown: load.html -> flip.html
import base64,hashlib,re,sys
s=open('load.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# the digits are drawn as shapes, not typed: each system places typed digits a little differently, and a small screen rounds them by a pixel
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F=TTFont('font_src/flip_v51.woff2');G=F.getGlyphSet();C=F.getBestCmap();shapes=[]
def ink(d):
    p=BoundsPen(G);G[C[ord(d)]].draw(p);return p.bounds
MID=(ink('1')[1]+ink('1')[3])/2
for d in'0123456789':
    b=ink(d);p=SVGPathPen(G,lambda v:str(round(v)));G[C[ord(d)]].draw(TransformPen(p,(1,0,0,-1,-(b[0]+b[2])/2,MID)));shapes.append(p.getCommands())
DIGITS="['"+"','".join(shapes)+"']"
sub('.cards{display:none}','''/* ---- Live sign: shows only while everything is live, see LIVE in the script ---- */
.menu{gap:calc(10*var(--u));padding:0 calc(12*var(--u)) 0 calc(18*var(--u))}.menu .brg{flex:none;width:calc(50*var(--u))}.menu b{font-size:calc(34*var(--u));white-space:nowrap}
.lv{margin-left:auto;display:flex;align-items:center;gap:calc(8*var(--u));height:calc(50*var(--u));padding:0 calc(12*var(--u));border-radius:calc(25*var(--u));background:#5c0d1c;box-shadow:inset 0 0 0 calc(2*var(--u)) #ff4257,0 0 calc(18*var(--u)) rgba(255,50,75,.55);font-size:calc(30*var(--u));font-weight:800;line-height:1;opacity:0;visibility:hidden;scale:.6;transition:opacity .3s,scale .45s cubic-bezier(.3,1.7,.5,1),visibility .3s}
.lv.on{opacity:1;visibility:visible;scale:1}
.lv i{position:relative;width:calc(18*var(--u));height:calc(18*var(--u));border-radius:50%;background:#ff2f48}.lv i::after{content:"";position:absolute;inset:0;border-radius:50%;background:#ff5468}.lv.on i::after{animation:onair 1.6s ease-out infinite}
@keyframes onair{to{transform:scale(2.4);opacity:0}}
/* ---- countdown: cards that flip like an old card clock. Digits: Sofia Sans Extra Condensed, SIL Open Font License 1.1 ---- */
.screen{grid-template-rows:calc(88*var(--u)) calc(150*var(--u)) calc(10*var(--u)) minmax(0,1fr) calc(240*var(--u)) calc(80*var(--u));grid-template-areas:"menu main video" "count main video" "count main chat" "map main chat" "map charts chat" "tick tick tick"}
.count{padding:calc(10*var(--u)) calc(13*var(--u))}.count p{padding:0 calc(5*var(--u));font-size:calc(34*var(--u));font-weight:700;line-height:1.1}
.count.run #hms{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.count:not(.run) .fl{display:none}
.count:not(.run) #hms{font-size:calc(100*var(--u));line-height:1.05;text-align:center;color:#ffe066}
.fl{--w:47;--h:100;--f:108;margin-top:calc(7*var(--u));display:flex;justify-content:space-between;align-items:center;color:#0a1550}
.fl u{display:grid;gap:calc(22*var(--u));text-decoration:none}.fl u::before,.fl u::after{content:"";width:calc(9*var(--u));height:calc(9*var(--u));border-radius:50%;background:#fff}
.fk{position:relative;width:calc(var(--w)*var(--u));height:calc(var(--h)*var(--u));font-size:calc(var(--f)*var(--u));line-height:calc(var(--h)*var(--u));perspective:calc(420*var(--u));filter:drop-shadow(0 calc(3*var(--u)) calc(9*var(--u)) rgba(110,150,255,.6))}
.fk s{position:absolute;left:0;right:0;height:calc(50% - 1*var(--u));overflow:hidden;text-decoration:none;text-align:center;backface-visibility:hidden}
.fk .t{top:0;border-radius:calc(9*var(--u)) calc(9*var(--u)) 0 0;background:linear-gradient(#fff,#e3eaff);transform-origin:50% 100%}
.fk .b{bottom:0;border-radius:0 0 calc(9*var(--u)) calc(9*var(--u));background:linear-gradient(#cbd6fb,#f4f7ff);transform-origin:50% 0}
.fk em{position:absolute;left:0;right:0;height:calc(var(--h)*var(--u));font-style:normal}.fk .t em{top:0}.fk .b em{bottom:0}.fk svg{display:block;width:100%;height:100%;fill:#0a1550}
.fk .up{visibility:hidden}
/* B: large hours and minutes, small seconds. C: one card each for days, hours, minutes and seconds */
.kB .fl{--w:60;--f:122}.kB .fk:nth-last-child(-n+2){--w:31;--h:54;--f:62;align-self:flex-end}
.kC .fl{--w:79;--h:80;--f:84}.kC .fl div{display:grid;justify-items:center;gap:calc(3*var(--u));color:#fff;font:600 calc(26*var(--u))/1 "Red Hat Display",sans-serif}.kC #days{display:none}
.mob .screen{grid-template-rows:none}.mob .fl{display:none}.mob .count #hms{position:static!important;width:auto!important;height:auto!important;clip-path:none!important}.mob .lv{width:calc(18*var(--u));height:calc(18*var(--u));padding:0;font-size:0}
.cards{display:none}''')
sub('<b>NYE 2027</b><div class="name">Menu button</div>','<b>NYE 2027</b><span class="lv" id="lv" role="status"></span><div class="name">Menu button</div>')
sub('<strong id="hms"></strong>','<strong id="hms" role="timer"></strong><div class="fl" id="fl" aria-hidden="true"></div>')
i=s.index("function tick(){");j=s.index("\n",i)
s=s[:i]+"""/* the digits as shapes, each centered on 0,0 */
const DIGITS="""+DIGITS+""",shape=t=>[...t].map((n,i)=>`<svg viewBox="-240 -410 480 820"><path d="${DIGITS[n]}"/></svg>`).join('');
/* the clock cards: each has the new digit behind, and two flaps that fall over it, first the old top half, then the new bottom half */
const flap=(k,c='')=>`<s class="${k} ${c}"><em></em></s>`,fcard=`<span class="fk">${flap('t')}${flap('b')}${flap('t','up')}${flap('b','up')}</span>`,noFlip=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* CLOCK: A = six equal cards, B = large hours and minutes with small seconds, C = days, hours, minutes and seconds with one card each */
const CLOCK=(/^#clock=([ABC])$/.exec(location.hash)||[])[1]||'@CLOCK@';$('.count').classList.add('k'+CLOCK);
$('#fl').innerHTML=CLOCK==='C'?['days','hours','min','sec'].map(n=>`<div>${fcard}${n}</div>`).join(''):CLOCK==='B'?fcard+fcard+'<u></u>'+fcard+fcard+fcard+fcard:[0,1,2].map(()=>fcard+fcard).join('<u></u>');if(CLOCK==='C')$('.count p span').textContent='Countdown to 2027';
const CARDS=[...document.querySelectorAll('.fk')].map(e=>({e,d:'',h:[...e.children],w(i,d){this.h[i].firstChild.innerHTML=shape(d)}}));
const flipTo=(c,d)=>{const was=c.d;if(was===d)return;c.d=d;c.h.forEach(h=>h.getAnimations().forEach(a=>a.cancel()));c.w(0,d);if(!was||noFlip||document.hidden)return c.w(1,d);
 c.w(1,was);c.w(2,was);c.w(3,d);
 c.h[2].animate([{visibility:'visible',transform:'rotateX(0)',filter:'brightness(1)'},{visibility:'visible',transform:'rotateX(-90deg)',filter:'brightness(.55)'}],{duration:230,easing:'cubic-bezier(.5,0,.9,.5)'});
 c.h[3].animate([{visibility:'visible',transform:'rotateX(90deg)',filter:'brightness(.6)'},{visibility:'visible',transform:'rotateX(0)',filter:'brightness(1)',offset:.62},{visibility:'visible',transform:'rotateX(14deg)',offset:.8},{visibility:'visible',transform:'rotateX(0)'}],{duration:330,delay:230}).finished.then(()=>c.w(1,d),()=>{})};
const put=(e,t)=>{if(e.textContent!==t)e.textContent=t};
function tick(){const x=Math.max(0,Math.floor((MIDNIGHT-Date.now())/1000)),d=Math.floor(x/864e2),t=[Math.floor(x/3600)%24,Math.floor(x/60)%60,x%60].map(pad);put($('#days'),x?d?`${d} ${d===1?'day':'days'}`:'Tonight':'');put($('#hms'),x?t.join(':'):'2027!');$('.count').classList.toggle('run',x>0);if(x)(CLOCK==='C'?[String(d),...t]:[...t.join('')]).forEach((n,i)=>flipTo(CARDS[i],n))}
/* ============ LIVE SIGN ============
   The red dot and "Live" show when the panels have finished loading, this device is online and every source below is true.
   SAMPLE STAGE: results and video are set to true by hand. When the real feeds are connected, start them as false and call
   live('results',true) after a good read and live('video',true) while the stream plays, and false when either stops.
   The chat already reports itself once its sheet is set. */
const LIVE={results:true,video:true,chat:true};
const live=(k,ok)=>{if(k)LIVE[k]=ok;const on=!booting&&navigator.onLine&&Object.values(LIVE).every(Boolean),e=$('#lv');if(on!==e.classList.contains('on')){e.classList.toggle('on',on);e.innerHTML='<i></i>Live'}};
['online','offline'].forEach(k=>addEventListener(k,()=>live()));"""+s[j:]
# checked five times a second, so a second is never skipped or late
sub("setInterval(tick,1000);","setInterval(tick,200);")
sub("go=()=>auto(BACK.auto!==false);","go=()=>{auto(BACK.auto!==false);live()};")
sub("e.className='cts '+(c||'')};","e.className='cts '+(c||'');if(CHAT_SHEET&&/^(Live|Reconnecting|No form link)$/.test(t))live('chat',t==='Live')};")
# the map panel is 24 units shorter: the overview map gives way
sub(".mp .ft .ov{height:calc(147*var(--u))",".mp .ft .ov{height:calc(123*var(--u))")
sub(".mp .n{top:calc(400*var(--u))",".mp .n{top:calc(388*var(--u))")
s=s.replace('@CLOCK@',sys.argv[1] if len(sys.argv)>1 else 'B')
b=re.search(r"const BUILD='([^']+)'",s)[1]
s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('flip.html','w').write(s);print(len(s))
