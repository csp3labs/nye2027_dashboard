# partner branding from the ASEAN dashboard (Globe, Huawei, CSP3 badge): phone.html -> brand.html
import base64,io
from PIL import Image
def pic(p,h):
    a=Image.open(p).convert('RGBA');a=a.resize((round(a.width*h/a.height),h),Image.LANCZOS);f=io.BytesIO();a.save(f,'WEBP',quality=92);return 'data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
s=open('phone.html').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
css='''
/* ---- partners: the ASEAN dashboard's own Globe, Huawei and CSP3 logos, on a light strip as on its banner, at the top right of the main tile ---- */
.brand{position:absolute;right:calc(14*var(--u));top:calc(10*var(--u));height:calc(74*var(--u));padding:0 calc(6*var(--u)) 0 calc(14*var(--u));display:flex;align-items:center;gap:calc(10*var(--u));z-index:1;border-radius:calc(20*var(--u));background:linear-gradient(100deg,#fff,#e6eeff)}
.brand img{width:auto;flex:none}.brand .gl{height:calc(41*var(--u))}.brand i{width:calc(2*var(--u));height:calc(46*var(--u));background:#1b469d;opacity:.35}.brand .bg{height:calc(68*var(--u))}
.brand p{display:grid;justify-items:center;gap:calc(4*var(--u));font-size:calc(15.5*var(--u));font-weight:800;line-height:1;letter-spacing:.02em;color:#0a1a4f}.brand p img{height:calc(38*var(--u))}
.mob .main{height:calc(1010*var(--u))}.mob .brand{top:auto;bottom:calc(8*var(--u));right:50%;translate:50% 0}.mob .mop{bottom:calc(140*var(--u))}.mob .sd{bottom:calc(100*var(--u))}
'''
k=s.rindex('</style>');s=s[:k]+css+s[k:]
sub('<div class="now" id="now"></div>','<div class="now" id="now"></div><div class="brand"><img class="gl" alt="Globe" src="'+pic('brand_src/globe.png',112)+'"><i></i><p><img alt="" src="'+pic('brand_src/huawei.png',160)+'">HUAWEI</p><img class="bg" alt="CSP3, Comprehensive Strategic Partnership 2026" src="'+pic('brand_src/csp3.png',300)+'"></div>')
open('brand.html','w').write(s);print(len(s))
