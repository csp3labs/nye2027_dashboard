# pick.html -> mobile.html: turns the phone view on and brings it up to date with the parts added after it. Runs after mkpick.py, before mkwide.py
import re,hashlib
s=open('pick.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('</style></head>');s=s[:i]+'''
/* ---- phone view, additions ---- */
.mob .menu .brg{width:calc(64*var(--u));height:calc(64*var(--u))}
.mob .sd{justify-content:center}
.mob .toast{position:fixed;z-index:21;bottom:calc(72*var(--u));width:max-content;max-width:calc(520*var(--u));font-size:calc(27*var(--u));text-align:center}
.mob #stop{top:auto;bottom:calc(68*var(--u));right:auto;left:calc(16*var(--u))}
.mob .cn li{font-size:calc(25*var(--u));gap:calc(10*var(--u))}
/* a slim ticker over the whole width; the chat button stands in the top bar */
.mob .tick{height:calc(52*var(--u));box-shadow:none}
.mob .tick .lb{width:auto;max-width:calc(232*var(--u));padding:0 calc(12*var(--u)) 0 calc(8*var(--u));gap:calc(8*var(--u));line-height:1.04}.mob .tick .lb p{font-size:calc(18*var(--u))}.mob .tick .lb b{font-size:calc(19*var(--u));letter-spacing:-.02em}
.mob .tick .lg{width:calc(46*var(--u));height:calc(34*var(--u));padding:calc(2*var(--u));border-radius:calc(7*var(--u))}.mob .tick .lg.full{padding:0}
.mob .tick .o{font-size:calc(29*var(--u));gap:calc(9*var(--u));letter-spacing:-.03em}.mob .tick .o>img:is([alt=Globe],[alt=Smart]){height:calc(32*var(--u))}.mob .tick .o>img[alt=DITO]{height:calc(21*var(--u))}
.mob .tick .o :is(.ok,.ko){font-size:calc(23*var(--u))}.mob .tick .o .ko{padding:calc(3*var(--u)) calc(7*var(--u));border-radius:calc(9*var(--u))}.mob .tick .o svg{width:calc(24*var(--u));height:calc(24*var(--u))}.mob .tick .ko span,.mob .tick .ko.many span{width:calc(28*var(--u));height:calc(28*var(--u));border-radius:calc(6*var(--u))}.mob .tick .ko span svg{width:100%;height:100%}
.mob .tick .it{gap:calc(30*var(--u));padding-right:calc(34*var(--u))}.mob .tick .mk{width:calc(36*var(--u))}.mob .tick .mk svg{width:calc(21*var(--u));height:calc(25*var(--u))}
.mob .menu{gap:calc(6*var(--u));padding:0 calc(10*var(--u))}.mob .menu b{font-size:calc(31*var(--u))}.mob .count{padding-inline:calc(14*var(--u))}
.mob .lv{flex:none;align-self:start;margin:calc(20*var(--u)) 0 0 calc(-2*var(--u));width:calc(12*var(--u));height:calc(12*var(--u));gap:0;background:none;box-shadow:none}.mob .lv i{flex:none;width:100%;height:100%}
.mob .gochat{position:static;flex:none;justify-content:center;width:calc(62*var(--u));height:calc(62*var(--u));margin-left:auto;padding:0;border:0;border-radius:calc(16*var(--u));box-shadow:none}
.mob .screen{padding-bottom:calc(70*var(--u))}.mob .chat{height:min(calc(840*var(--u)),calc(100svh - 180*var(--u)))}
.mob .drawer{padding-bottom:calc(28*var(--u))}
'''+s[i:]
# the chat button moves from the bottom of the page into the top bar, as an icon
m=re.search(r'\n<button class="mb gochat" id="goChat">(<svg.*?</svg>)Chat</button>',s);s=s.replace(m[0],'')
sub('<span class="lv" id="lv" role="status"></span>','<span class="lv" id="lv" role="status"></span><button class="mb gochat" id="goChat" aria-label="Go to the live chat">'+m[1]+'</button>')
# the setting is read before the first panel is drawn: a phone shows its panels at once, without the big screen's opening
sub("const PHONE_VIEW=false;\n","")
sub('<div class="screen" id="screen"><script>try{let b=null;try{b=sessionStorage.getItem(\'nye_view\')}catch{}if(!b','<div class="screen" id="screen"><script>const PHONE_VIEW=true; /* false: the big screen layout on every device */\ntry{let b=null;try{b=sessionStorage.getItem(\'nye_view\')}catch{}if(!(PHONE_VIEW&&innerWidth<=1100&&innerHeight>innerWidth)&&!b')
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('mobile.html','w').write(s);print(len(s))
