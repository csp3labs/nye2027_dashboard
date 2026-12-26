# the ticker as an amber bar with the operators' logos directly on it: fresh.html -> bar.html
import base64,hashlib,io,re
from PIL import Image
s=open('fresh.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
from lg import load,dark # darker names, so they read on amber: Smart's green, Globe's blue, DITO's red and its thin line
def logo(f):
    k=f[:-4];b=io.BytesIO();dark(load(f),k).save(b,'WEBP',lossless=True);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
sub('.cards{display:none}','''/* ---- ticker: an amber bar with dark figures, so it stands apart from the dark panels. The logos stand directly on it, their names in darker shades ---- */
.tick{border-color:#ffdf8a;background:linear-gradient(#ffc83d,#ffb014);box-shadow:0 0 calc(26*var(--u)) rgba(255,180,40,.5);color:#1a1033}
.tick .lb{color:#fff;background:linear-gradient(100deg,#3d1a99,#6b35e0);box-shadow:calc(5*var(--u)) 0 calc(14*var(--u)) rgba(70,30,0,.45)}
.tick .o>img{height:calc(54*var(--u))}.tick .o>img[alt=Globe]{height:calc(60*var(--u))}
.tick .dl{color:#00358f}.tick .ul{color:#8a0046}.tick .pg{color:#4d2600}.tick .o .ok{color:#004d27}.tick .o .ko{color:#fff;background:#b3132b}
.mob .tick .o>img{height:calc(38*var(--u))}.mob .tick .o>img[alt=Globe]{height:calc(44*var(--u))}
.cards{display:none}''')
sub("const FEED=CATS.flatMap(","/* the operators' logos with darker names, for the amber bar */\nconst BARLOGO={Smart:'"+logo('smart.png')+"',Globe:'"+logo('globe.png')+"',DITO:'"+logo('dito.png')+"'};\nconst FEED=CATS.flatMap(")
sub("body:()=>DATA[l].ops.map(o=>`","body:()=>BARORDER.map(n=>DATA[l].ops.find(o=>o.name===n)).map(o=>`")
sub("const FEED=CATS.flatMap(","/* the order of the operators in the ticker: Globe always first */\nconst BARORDER=['Globe','Smart','DITO'];\nconst FEED=CATS.flatMap(")
sub('<span class="o"><img src="${LOGO[o.name]}" alt="${o.name}">','<span class="o"><img src="${BARLOGO[o.name]}" alt="${o.name}">')
b=re.search(r"const BUILD='([^']+)'",s)[1]
s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('bar.html','w').write(s);print(len(s))
