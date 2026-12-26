# pinned QR code message in the live chat: fly.html -> qr.html
s=open('fly.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
css='''
/* ---- pinned message with a QR code to this page, at the top of the live chat ---- */
.pinm{display:flex;align-items:center;gap:calc(15*var(--u));flex:none;margin-bottom:calc(14*var(--u));padding:calc(12*var(--u));border-radius:calc(18*var(--u));background:rgba(107,53,224,.38);box-shadow:inset 0 0 0 calc(2*var(--u)) #a77bff}
.pinm .qr{flex:none;width:calc(208*var(--u));height:calc(208*var(--u));border-radius:calc(8*var(--u));background:#fff;display:block}
.pinm p{margin:0;font-size:calc(28*var(--u));line-height:1.2;font-weight:700;color:#fff}.pinm small{display:flex;align-items:center;gap:calc(6*var(--u));font-size:calc(26*var(--u));font-weight:500;color:#d9c4ff;margin-bottom:calc(8*var(--u))}.pinm small svg{width:calc(22*var(--u));height:calc(22*var(--u));flex:none}
.msgs li.past{visibility:hidden}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
sub('<h3>Live chat</h3><ul class="msgs"','<h3>Live chat</h3><div class="pinm" id="pinm"></div><ul class="msgs"')
sub("const CHAT=[","""/* QR code library: qrcode-generator 2.0.4, Copyright (c) 2009 Kazuhiko Arase, MIT license */
"""+open('qrcode.min.js').read().strip().replace('"use strict";','')+"""
/* PAGE_URL: the web address people get when they scan the pinned QR code. Put the event page's address here.
   While it is empty, the code uses the address the page is opened from, or STAND_IN when that is a file, a preview or this computer. */
const PAGE_URL='',STAND_IN='https://claude.ai/artifact/CkkB6mEBqTC7PKMeeVVe8P';
const CHAT=[""")
i=s.index("$('#msgs').innerHTML=");j=s.index('\n',i)
s=s[:j]+"""
const pageUrl=()=>{if(PAGE_URL)return PAGE_URL;const l=location;return self===top&&/^https?:$/.test(l.protocol)&&!/^(localhost|127\\.|\\[|10\\.|192\\.168\\.|172\\.(1[6-9]|2\\d|3[01])\\.)|\\.local$/.test(l.hostname)?l.origin+l.pathname:STAND_IN};
const qrSvg=t=>{const q=qrcode(0,'L');q.addData(t);q.make();const n=q.getModuleCount(),m=4;let d='';for(let y=0;y<n;y++)for(let x=0,w;x<n;x+=w+1){w=0;while(x+w<n&&q.isDark(y,x+w))w++;if(w)d+=`M${x+m} ${y+m}h${w}v1h-${w}z`}return`<svg class="qr" viewBox="0 0 ${n+m*2} ${n+m*2}" role="img" aria-label="QR code to this page"><path fill="#fff" d="M0 0h${n+m*2}v${n+m*2}H0z"/><path fill="#050817" d="${d}"/></svg>`};
$('#pinm').innerHTML=qrSvg(pageUrl())+'<div><small><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M15 2l7 7-2 1-1-.5-4 4 .5 4.500L14 19.500 9.500 15 3 21.500 2.500 21 9 14.500 4.500 10 6 8.500l4.500.5 4-4L14 4z"/></svg>Pinned</small><p>Scan to open this page</p></div>';
/* older messages leave as a whole, never cut in half */
const fitChat=()=>{const u=$('#msgs'),t=u.getBoundingClientRect().top-1;for(const l of u.children)l.classList.toggle('past',l.getBoundingClientRect().top<t)};
fitChat();document.fonts.ready.then(fitChat);addEventListener('resize',()=>setTimeout(fitChat,300));"""+s[j:]
# the units are shown inside the centre phone only
sub('<div class="unit" id="unit"></div>','');i=s.index("$('#unit').innerHTML=");j=s.index('\n',i);assert s[i:j].endswith("</span>';");s=s[:i]+s[j+1:]
open('qr.html','w').write(s);print(len(s))
