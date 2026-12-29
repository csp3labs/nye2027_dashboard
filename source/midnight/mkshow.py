# midnight show: show.src.html + art.js + sparks.js + holo.js (made by mkholo.py) + fonts, logos, map data, sound/show.mp3 (made by music.py) -> one html file
# usage: python3 mkshow.py <brand_src folder> <out.html>
import sys,io,base64
from PIL import Image
brand,out=sys.argv[1:3]
uri=lambda b,t:f'data:{t};base64,'+base64.b64encode(b).decode()
def pic(p,h):
    a=Image.open(f'{brand}/{p}').convert('RGBA');f=io.BytesIO();a.resize((round(a.width*h/a.height),h),Image.LANCZOS).save(f,'WEBP',quality=92);return uri(f.getvalue(),'image/webp')
R=lambda p:open(p).read();B=lambda p:open(p,'rb').read()
V={'@FONT@':uri(B('font.woff2'),'font/woff2'),'@ANIMALS@':uri(B('animals.ttf'),'font/ttf'),'@CHARS@':uri(B('chars.ttf'),'font/ttf'),'@GLOBE@':pic('globe.png',160),'@HUAWEI@':pic('huawei.png',200),'@CSP@':pic('csp3.png',320),
 '@DATA@':R('holo.json'),'@HOLO@':R('holo.js'),'@TURN@':R(brand+'/turn.js'),'@ART@':R('art.js'),'@SPARKS@':R('sparks.js'),'@ICONS@':R('icons.js'),'@GOATS@':R('goats.js'),'@SOUND@':base64.b64encode(B('sound/show.mp3')).decode(),'@THREE@':R('three.iife.js').replace('</script','<\\/script')}
s=R('show.src.html')
# extra words after the file name: goat=B picks the goat, choices makes the page to choose from
for a in sys.argv[3:]:
    if a=='choices':s=s.replace('CHOICES=false','CHOICES=true');s=s.replace('<title>Welcome 2027 midnight show','<title>Goat choices for the midnight show');i=s.index('content="Welcome 2027');s=s[:i]+'content="Goat choices for the midnight show: six goats made of golden sparks, shown one at a time in the red Chinese zodiac scene. Press a name to see it form.'+s[s.index('">',i):]
    if a.startswith('goat='):s=s.replace("GOAT='C'","GOAT='%s'"%a[5:])
for k,v in V.items():
    assert s.count(k)==1,k;s=s.replace(k,v)
open(out,'w').write(s);print(out,len(s))
