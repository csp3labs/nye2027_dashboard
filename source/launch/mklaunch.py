# kickoff launch page v2: launch.src.html + holo.js + three.iife.js + holo.json + pictures -> launch.html
# usage: python3 mklaunch.py <brand_src folder> <out.html> [dashboard file name, or the word loop for the page that plays by itself again and again]   (photos: photos/bgc-1.jpg, bgc-2.jpg, bgc-3.jpg (upright), moa-1.jpg, mkt-1.jpg ...; an optional credit in photos/bgc-1.txt ...)
import sys,io,base64,os,glob,json
from PIL import Image
brand,out=sys.argv[1:3];dash=sys.argv[3] if len(sys.argv)>3 else 'index.html';loop=dash=='loop'
if loop:dash='about:blank'
uri=lambda b,t:f'data:{t};base64,'+base64.b64encode(b).decode()
def web(im,q):
    f=io.BytesIO();im.save(f,'WEBP',quality=q);return uri(f.getvalue(),'image/webp')
def pic(p,h):
    a=Image.open(f'{brand}/{p}').convert('RGBA');return web(a.resize((round(a.width*h/a.height),h),Image.LANCZOS),92)
R=lambda p:open(p).read()
V={'@FONT@':uri(open('font.woff2','rb').read(),'font/woff2'),'@GLOBE@':pic('globe.png',160),'@HUAWEI@':pic('huawei.png',200),'@CSP@':pic('csp3.png',320),'@DASH@':dash,'@FILM@':base64.b64encode(open('opti-film.mp4','rb').read()).decode(),'@SOUNDS@':json.dumps({k:base64.b64encode(open(f'sound/{k}.mp3','rb').read()).decode() for k in('press','rise','load','count')}),'@DATA@':json.dumps({**json.load(open('holo.json')),'luz':json.load(open('terr.json'))},separators=(',',':')),'@HOLO@':R('holo.js'),'@TURN@':R(brand+'/turn.js'),'@THREE@':R('three.iife.js').replace('</script','<\\/script')}
for k in('bgc','moa','mkt'):
    L=[]
    for p in sorted(glob.glob(f'photos/{k}-*.jpg')):
        c=p[:-4]+'.txt';L.append({'src':uri(open(p,'rb').read(),'image/jpeg'),'credit':R(c).strip() if os.path.exists(c) else ''})
    V[f'@PH_{k.upper()}@']=json.dumps(L).replace('<','\\u003c')
s=R('launch.src.html');import re
if loop:assert 'const LOOP=false' in s;s=s.replace('const LOOP=false','const LOOP=true')
sol=json.load(open('solutions/sol.json')) if re.search(r'SOLUTIONS=true',s) else {}
V['@SOL@']=json.dumps({k:{'p':p,'img':uri(open(f'solutions/sol-{k}.webp','rb').read(),'image/webp')} for k,p in sol.items()})
for k,v in V.items():
    assert k in s,k;s=s.replace(k,v)
open(out,'w').write(s);print(out,len(s))
