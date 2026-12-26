# menu.html -> logo.html (and panelf.html -> panell.html): Smart in Globe's proportions, DITO lettering only. Run after python3 mkmenu.py <version>
import base64,io,re,sys,hashlib
import numpy as np
from PIL import Image,ImageFilter
from lg import dark
K=3 # Globe's own picture is 307 x 120: symbol 118 high, capitals 46 high, 17 between them. Everything here is 3 times that.
def op(f):return Image.open('tick_src/'+f).convert('RGBA')
def big(im,h):
    k=h/im.height;p=im.convert('RGBa').resize((round(im.width*k),h),Image.LANCZOS).convert('RGBA')
    return p
def smart(f,cut,cap):
    im=op(f);im=im.crop(im.getbbox());a=np.array(im)[...,3]>60;cols=np.where(a.any(0))[0]
    gap=[(x,y) for x,y in zip(cols,cols[1:]) if y-x>4][0] if cut is None else cut
    s=im.crop((0,0,gap[0]+1,im.height));s=s.crop(s.getbbox());t=im.crop((gap[1],0,im.width,im.height));t=t.crop(t.getbbox())
    S=np.where((np.array(t)[:,:round(t.height*.6)][...,3]>60).any(1))[0];hS=S[-1]-S[0]+1
    s=big(s,118*K);t=big(t,round(t.height*cap*K/hS));w=s.width+17*K+t.width
    o=Image.new('RGBA',(w+2*K,120*K));o.paste(s,(K,K));o.paste(t,(K+s.width+17*K,60*K-t.height//2));return o,s.width+K+8*K
def uri(im):
    b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
light,_=smart('ph_Smart.png',None,47);bar,cut=smart('smart.png',None,45)
a=np.array(bar);a[:,cut:,:3]=(0,72,38);bar=Image.fromarray(a)
d=op('ph_DITO.png').crop((0,0,1228,389)).resize((820,round(389*820/1228)),Image.LANCZOS)
b=op('dito.png');b=dark(b.resize((b.width*3,b.height*3),Image.LANCZOS),'dito').crop((0,0,b.width*3,round(87.5*3)))
light.save('nl_Smart.png');d.save('nl_DITO.png');bar.save('nb_Smart.png');b.save('nb_DITO.png')
def swap(s,const,new):
    i=s.index('const '+const+'={')
    for n,u in new.items():
        m=re.compile(r"([{,]"+n+r":)'data:[^']+'").search(s,i);assert m,n;s=s[:m.start()]+m[1]+"'"+u+"'"+s[m.end():]
    return s
L={'Smart':uri(light),'DITO':uri(d)}
s=swap(open('menu.html').read(),'LOGO',L);s=swap(s,'BARLOGO',{'Smart':uri(bar),'DITO':uri(b)})
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
sub('.tick .o>img[alt=Globe]{height:calc(60*var(--u))}','.tick .o>img:is([alt=Globe],[alt=Smart]){height:calc(60*var(--u))}.tick .o>img[alt=DITO]{height:calc(40*var(--u))}')
sub('.mob .tick .o>img{height:calc(38*var(--u))}.mob .tick .o>img[alt=Globe]{height:calc(44*var(--u))}','.mob .tick .o>img:is([alt=Globe],[alt=Smart]){height:calc(44*var(--u))}.mob .tick .o>img[alt=DITO]{height:calc(29*var(--u))}')
# in the claude.ai viewer a page may only save files through its downloads function
sub("const download=(blob,name)=>{const a","""let saver=null;try{window.claude?.use?.('downloads').then(n=>saver=n,()=>{})}catch{}
const download=async(blob,name)=>{if(window.claude?.use){const c=saver||await Promise.race([window.claude.use('downloads'),new Promise(r=>setTimeout(r,5000))]);if(!c)throw{code:'unavailable'};await c.save({filename:name,data:blob});return}
 const a""")
sub("const exportSheet=()=>{","const notSaved=e=>toast(e?.code==='declined'?'Not saved':'This view cannot save files. Open the dashboard in Chrome or Edge.',7000);\nconst exportSheet=()=>{")
sub(".csv`);toast('Sheet exported')};",".csv`).then(()=>toast('Sheet exported'),notSaved)};")
sub("if(!blob)throw 0;download(blob,`NYE2027-dashboard-${stamp()}.png`);toast('Picture saved')}","if(!blob)throw 0;await download(blob,`NYE2027-dashboard-${stamp()}.png`).then(()=>toast('Picture saved'),notSaved)}")
CSS='.op img[alt=DITO]{scale:.86;transform-origin:left center}.ph:not([data-at="0"]) .op img[alt=DITO]{scale:.76;transform-origin:center}'
i=s.index('</style></head>');s=s[:i]+CSS+s[i:]
b=re.search(r"const BUILD='([^']+)'",s)[1];s=s.replace(b,hashlib.sha256(s.encode()).hexdigest()[:10])
open('logo.html','w').write(s);print(len(s))
p=open('panelf.html').read();open('panell.html','w').write(swap(p,'LOGO',L))
