# the pictures of the countdown, put together from the posters for 31 December 2026. python3 pics.py <folder with the posters> <photos folder>
# needs: pip install pillow fonttools brotli. The posters are not in this repository
# BGC: crops are left, top, width in a 400 x 500 poster; the name line of each poster is replaced by a larger one
import sys,glob,io
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
src,out=sys.argv[1:3]
f=TTFont('font.woff2');f.flavor=None;b=io.BytesIO();f.save(b)
def font(s):
    b.seek(0);t=ImageFont.truetype(io.BytesIO(b.getvalue()),s)
    try:t.set_variation_by_axes([800])
    except Exception:pass
    return t
P=lambda n:Image.open(glob.glob(f'{src}/*{n}.jpg')[0]).convert('RGB')
def tile(n,name,x,y,w,W,H,cap,fs):
    k=2882/400;p=P(n).crop([round(v*k) for v in(x,y,x+w,y+w*H/W)]).resize((W,H),Image.LANCZOS)
    m=Image.new('RGB',(W,H+cap),(7,20,48));m.paste(p,(0,0));ImageDraw.Draw(m).text((W/2,H+cap/2),name,font=font(fs),fill=(255,222,150),anchor='mm');return m
def sheet(rows,g,dst):
    W=sum(t.width for t in rows[0])+g*(len(rows[0])-1);H=sum(r[0].height for r in rows)+g*(len(rows)-1);m=Image.new('RGB',(W,H),(60,150,190));y=0
    for r in rows:
        x=0
        for t in r:m.paste(t,(x,y));x+=t.width+g
        y+=r[0].height+g
    m.save(f'{out}/{dst}',quality=86);print(dst,m.size)
k=2882/400;P(772).crop([0,0,2882,round(391*k)]).resize((880,round(880*391/400)),Image.LANCZOS).save(f'{out}/bgc-1.jpg',quality=88)
sheet([[tile(778,'SB19',12,172,374,900,430,82,58)],[tile(773,'IV OF SPADES',0,170,400,900,430,82,58)]],8,'bgc-2.jpg')
a=[(777,'RICO BLANCO',80,170,275),(779,'THE DAWN',38,128,350),(774,'JANINE BERDIN',62,168,290),(780,'XONARA',8,138,380),(775,'LEGIT STATUS',10,146,370),(776,'MIGS BUSTOS & CHRISTI McGARRY',66,166,284)]
T=[tile(n,s,x,y,w,612,360,76,30 if '&' in s else 48) for n,s,x,y,w in a]
sheet([T[:3],T[3:]],8,'bgc-3.jpg')

def cut(n,box,W,dst,cap=()):
    """box in parts of the poster's width and height, W pixels wide, with lines of names below it"""
    p=P(n);p=p.crop([round(v*(p.height if i%2 else p.width)) for i,v in enumerate(box)]);H=round(W*p.height/p.width);h=sum(round(f*1.5) for _,f in cap)
    m=Image.new('RGB',(W,H+h),(7,20,48));m.paste(p.resize((W,H),Image.LANCZOS),(0,0));y=H
    for t,f in cap:ImageDraw.Draw(m).text((W/2,y+f*.75),t,font=font(f),fill=(255,222,150),anchor='mm');y+=round(f*1.5)
    m.save(f'{out}/{dst}',quality=86);print(dst,m.size)
# Mall of Asia: one tall poster, cut into its title, its line-up and the globe with the date
cut(801,(0,0,1,.317),1300,'moa-1.jpg');cut(801,(0,.317,1,.735),1609,'moa-2.jpg');cut(801,(0,.729,1,.905),1300,'moa-3.jpg')
# Makati: the title poster and the performers of the wide one
cut(790,(0,.12,1,.69),1200,'mkt-1.jpg');cut(789,(.36,.015,.985,.865),1560,'mkt-2.jpg',[('BEN & BEN    SB GIRLS    DIONELA    ITCHYWORMS    DNA',50),('“THE NOTEBOOK THE MUSICAL” CAST',50)])
